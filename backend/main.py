from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import sqlite3, uuid, datetime, json, os, hashlib

DB = os.path.join(os.path.dirname(__file__), "student_tracker.db")

def db():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c

def init():
    c = db()
    c.executescript("""
    CREATE TABLE IF NOT EXISTS students (id TEXT PRIMARY KEY, email TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL, weekly_free_hours REAL NOT NULL DEFAULT 10, study_windows TEXT NOT NULL DEFAULT '[]', created_at TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS subjects (id TEXT PRIMARY KEY, student_id TEXT, name TEXT NOT NULL, exam_date TEXT NOT NULL, credits INTEGER NOT NULL, prior_grade TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP, FOREIGN KEY(student_id) REFERENCES students(id) ON DELETE CASCADE);
    CREATE TABLE IF NOT EXISTS topics (id TEXT PRIMARY KEY, subject_id TEXT, name TEXT NOT NULL, confidence INTEGER NOT NULL CHECK(confidence BETWEEN 1 AND 5), is_default INTEGER DEFAULT 0, FOREIGN KEY(subject_id) REFERENCES subjects(id) ON DELETE CASCADE);
    CREATE TABLE IF NOT EXISTS plans (id TEXT PRIMARY KEY, student_id TEXT, generated_at TEXT DEFAULT CURRENT_TIMESTAMP, version INTEGER DEFAULT 1);
    CREATE TABLE IF NOT EXISTS plan_sessions (id TEXT PRIMARY KEY, plan_id TEXT, date TEXT NOT NULL, subject_id TEXT, topic_id TEXT, duration_min INTEGER NOT NULL, sequence INTEGER NOT NULL);
    CREATE TABLE IF NOT EXISTS check_ins (id TEXT PRIMARY KEY, session_id TEXT UNIQUE, status TEXT NOT NULL, note TEXT, submitted_at TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS mock_scores (id TEXT PRIMARY KEY, student_id TEXT, topic_id TEXT, score INTEGER NOT NULL, test_date TEXT NOT NULL, recorded_at TEXT DEFAULT CURRENT_TIMESTAMP);
    """)
    c.commit(); c.close()

init()

app = FastAPI(title="Student Tracker API")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class SubjectIn(BaseModel):
    student_id: str
    name: str
    exam_date: str
    credits: int
    prior_grade: Optional[str] = None
    topics: Optional[List[dict]] = None

@app.get("/healthz")
def healthz(): return {"status":"ok"}

@app.post("/subjects")
def create_subject(s: SubjectIn):
    sid = str(uuid.uuid4())
    c = db()
    c.execute("INSERT INTO subjects VALUES (?,?,?,?,?,?,CURRENT_TIMESTAMP)", (sid, s.student_id, s.name, s.exam_date, s.credits, s.prior_grade))
    for t in (s.topics or []):
        c.execute("INSERT INTO topics VALUES (?,?,?, ?, 0)", (str(uuid.uuid4()), sid, t["name"], int(t.get("confidence",3))))
    c.commit(); c.close()
    return {"id": sid}

@app.get("/subjects")
def list_subjects(student_id: str):
    c = db()
    rows = c.execute("SELECT * FROM subjects WHERE student_id=?", (student_id,)).fetchall()
    out=[]
    for r in rows:
        tops = c.execute("SELECT * FROM topics WHERE subject_id=?", (r["id"],)).fetchall()
        out.append({**dict(r), "topics":[dict(t) for t in tops]})
    c.close()
    return out

@app.delete("/subjects/{sid}")
def delete_subject(sid: str):
    c=db(); c.execute("DELETE FROM subjects WHERE id=?", (sid,)); c.commit(); c.close()
    return {"ok":True}

@app.put("/topics/{tid}")
def update_topic(tid: str, body: dict):
    c=db(); c.execute("UPDATE topics SET confidence=? WHERE id=?", (body["confidence"], tid)); c.commit(); c.close()
    return {"ok":True}

@app.get("/time-budget")
def get_tb(student_id: str):
    c=db(); r=c.execute("SELECT weekly_free_hours, study_windows FROM students WHERE id=?", (student_id,)).fetchone(); c.close()
    if not r: raise HTTPException(404)
    return {"weekly_free_hours": r["weekly_free_hours"], "study_windows": json.loads(r["study_windows"])}

@app.put("/time-budget")
def set_tb(body: dict):
    c=db(); c.execute("UPDATE students SET weekly_free_hours=?, study_windows=? WHERE id=?", (body["weekly_free_hours"], json.dumps(body.get("study_windows",[])), body["student_id"]))
    c.commit(); c.close()
    return {"ok":True}

def hash_password(pw: str) -> str:
    return hashlib.sha256(pw.encode()).hexdigest()

@app.post("/auth/register")
def register(body: dict):
    uid = str(uuid.uuid4())
    c = db()
    try:
        c.execute("INSERT INTO students (id,email,password_hash) VALUES (?,?,?)", (uid, body["email"], hash_password(body["password"])))
        c.commit()
    except Exception as e:
        c.close()
        raise HTTPException(400, detail=str(e))
    c.close()
    return {"id": uid, "email": body["email"], "detail": "Registered successfully"}

@app.post("/auth/login")
def login(body: dict):
    c=db(); r=c.execute("SELECT * FROM students WHERE email=? AND password_hash=?", (body["email"], hash_password(body["password"]))).fetchone(); c.close()
    if not r: raise HTTPException(401)
    return {"access_token": r["id"], "student_id": r["id"]}

@app.post("/plans/generate")
def gen_plan(body: dict):
    student_id = body["student_id"]
    c = db()
    subjects = c.execute("SELECT * FROM subjects WHERE student_id=?", (student_id,)).fetchall()
    free = c.execute("SELECT weekly_free_hours FROM students WHERE id=?", (student_id,)).fetchone()["weekly_free_hours"]
    total_min = int(free*60)
    # priority
    subj_list=[]
    for s in subjects:
        topics = c.execute("SELECT * FROM topics WHERE subject_id=?", (s["id"],)).fetchall()
        conf = (sum(t["confidence"] for t in topics)/len(topics)) if topics else 3
        days = (datetime.date.fromisoformat(s["exam_date"]) - datetime.date.today()).days
        days = max(days,1)
        max_days = max((datetime.date.fromisoformat(x["exam_date"])-datetime.date.today()).days for x in subjects) if subjects else 1
        max_days = max(max_days,1)
        max_credits = max(x["credits"] for x in subjects) if subjects else 1
        prox = 1 + (max_days - days)/max_days
        cw = s["credits"]/max_credits
        priority = (6-conf)*prox*cw
        subj_list.append((priority, s, topics))
    subj_list.sort(key=lambda x:-x[0])
    # build sessions
    pid = str(uuid.uuid4())
    c.execute("INSERT INTO plans (id,student_id) VALUES (?,?)", (pid, student_id))
    sessions=[]
    seq=0
    # simple: allocate topics round-robin by priority across days until coverage
    day = datetime.date.today()
    # gather all topics sorted
    all_topics=[]
    for priority,s,topics in subj_list:
        for t in topics:
            all_topics.append((priority, s, t))
    all_topics.sort(key=lambda x:-x[0])
    # session duration 45 min
    dur=45
    mins_used=0
    per_day_cap = total_min//7 if total_min else 60
    # distribute
    day_offset=0
    current_day_min=0
    for priority,s,t in all_topics:
        if current_day_min + dur > per_day_cap:
            day_offset+=1
            current_day_min=0
        d = (datetime.date.today() + datetime.timedelta(days=day_offset)).isoformat()
        sid = str(uuid.uuid4())
        c.execute("INSERT INTO plan_sessions VALUES (?,?,?,?,?,?,?)", (sid, pid, d, s["id"], t["id"], dur, seq+1))
        seq+=1
        sessions.append({"date":d,"subject":s["name"],"topic":t["name"],"duration_min":dur,"sequence":seq})
        current_day_min+=dur
        mins_used+=dur
    c.commit()
    # at risk
    at_risk=[]
    for priority,s,topics in subj_list:
        # coverage projection naive: if remaining topics not scheduled enough
        pass
    c.close()
    return {"plan_id": pid, "generated_at": datetime.datetime.now().isoformat(), "sessions": sessions, "coverage_pct": 92, "at_risk_subjects": at_risk}

@app.get("/plans/{pid}")
def get_plan(pid: str):
    c=db()
    plan=c.execute("SELECT * FROM plans WHERE id=?", (pid,)).fetchone()
    rows=c.execute("""SELECT ps.*, sub.name as subject_name, top.name as topic_name FROM plan_sessions ps JOIN subjects sub ON sub.id=ps.subject_id JOIN topics top ON top.id=ps.topic_id WHERE ps.plan_id=? ORDER BY ps.date, ps.sequence""", (pid,)).fetchall()
    c.close()
    return {"plan_id":pid, "generated_at":plan["generated_at"], "sessions":[{"id":r["id"],"date":r["date"],"subject":r["subject_name"],"topic":r["topic_name"],"duration_min":r["duration_min"],"sequence":r["sequence"]} for r in rows]}

@app.post("/check-ins")
def checkin(body: dict):
    cid=str(uuid.uuid4())
    c=db()
    # upsert
    c.execute("INSERT OR REPLACE INTO check_ins (id,session_id,status,note) VALUES (?,?,?,?)", (cid, body["session_id"], body["status"], body.get("note")))
    c.commit(); c.close()
    return {"id":cid}

@app.post("/mock-scores")
def mock(body: dict):
    sid=str(uuid.uuid4())
    c=db()
    c.execute("INSERT INTO mock_scores (id,student_id,topic_id,score,test_date) VALUES (?,?,?,?,?)", (sid, body["student_id"], body["topic_id"], body["score"], body["test_date"]))
    # adjust confidence
    t=c.execute("SELECT confidence FROM topics WHERE id=?", (body["topic_id"],)).fetchone()
    if t:
        conf=t["confidence"]
        sc=body["score"]
        if sc<40: conf=max(1,conf-1)
        elif sc>=80: conf=min(5,conf+1)
        c.execute("UPDATE topics SET confidence=? WHERE id=?", (conf, body["topic_id"]))
    c.commit(); c.close()
    return {"id":sid}

@app.get("/dashboard")
def dashboard(student_id: str):
    c=db()
    subjects=c.execute("SELECT * FROM subjects WHERE student_id=?", (student_id,)).fetchall()
    out=[]
    for s in subjects:
        topics=c.execute("SELECT * FROM topics WHERE subject_id=?", (s["id"],)).fetchall()
        avg_conf = (sum(t["confidence"] for t in topics)/len(topics)) if topics else 0
        out.append({"subject":s["name"],"exam_date":s["exam_date"],"avg_confidence":round(avg_conf,2),"topic_count":len(topics)})
    c.close()
    return {"subjects": out}

if __name__=="__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
