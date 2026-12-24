# Technical Requirements Document — Backlog Recovery Platform

**Source:** PRD v1.0  
**Status:** Draft for engineering review  
**Owner:** Engineering  
**Version:** 1.0

---

## Contents

1. [Overview](#1-overview)
2. [System Architecture](#2-system-architecture)
3. [Functional Requirements (mapped to PRD)](#3-functional-requirements-mapped-to-prd)
4. [Non-functional Requirements](#4-non-functional-requirements)
5. [Data Model](#5-data-model)
6. [API Specification](#6-api-specification)
7. [Plan-Generation & Adaptive Algorithm](#7-plan-generation--adaptive-algorithm)
8. [Security & Privacy](#8-security--privacy)
9. [Infrastructure & Deployment](#9-infrastructure--deployment)
10. [Monitoring & Observability](#10-monitoring--observability)
11. [PRD → TRD Traceability](#11-prd---trd-traceability)

---

## 1. Overview

**Purpose:** This TRD translates the PRD into engineering requirements so the platform can be built, tested, and operated during the one-semester pilot.

**Problem restated:** Students with multiple backlogs need a single, prioritized, time-aware recovery plan built from their academic performance and available time — not a generic syllabus.

**Primary users:** Students (≥2 active backlogs), Mentors/Faculty (read-only), Pilot Admin.

**Assumptions:**

- Web-responsive application (no native mobile apps in v1).
- Manual entry of backlogs, topic confidence, and mock-test scores.
- No automated integration with university SIS/LMS in v1.
- Single institution pilot; single-tenant data isolation by student.

---

## 2. System Architecture

### High-level stack

| Layer | Technology (recommended) | Rationale |
|---|---|---|
| Frontend | React 18 + Vite, Tailwind CSS | Fast, responsive, easy to hire/train |
| Backend | Node.js + Express or Python FastAPI | REST API, JSON, plan-generation logic |
| Database | PostgreSQL 15+ | Relational data, ACID, query flexibility |
| Auth | JWT (access + refresh tokens) | Stateless, simple session management |
| Hosting | Vercel/Netlify (frontend) + Render/Railway (backend + DB) | Low ops overhead for pilot |

### Component diagram (text)

```
Student Browser (React)
      │ HTTPS / REST
      ▼
API Gateway / Load Balancer
      │
      ▼
┌───────────────┐      ┌──────────────┐
│ Auth Service  │      │ Plan Engine  │
│ (JWT issue)   │      │ (priority,   │
└───────────────┘      │  scheduling) │
      │                └──────┬───────┘
      ▼                       │
┌───────────────┐      ┌──────▼───────┐
│ API Service   │─────▶│ PostgreSQL   │
│ (CRUD, auth)  │      │ (students,   │
└───────────────┘      │  plans,      │
                       │  checkins)   │
                       └──────────────┘
```

Data flow: student inputs → auth → plan engine computes schedule → persisted to PostgreSQL → served to frontend on daily view.

---

## 3. Functional Requirements

Each TRD requirement maps to one or more PRD functional requirements (FR-01…FR-08).

### TR-FR-01 — Backlog subject CRUD (maps PRD FR-01)

System shall store, update, and delete backlog subjects per student with: subject name, exam date, credits, prior grade, and created/updated timestamps.

**Technical detail:** Subjects belong to one student; cascade delete topics when a subject is removed.

### TR-FR-02 — Topic management & confidence rating (maps PRD FR-02)

System shall support topics within a subject, each with a confidence rating (integer 1–5). Default topic lists may be seeded per subject name.

**Technical detail:** Confidence rating stored as smallint CHECK (1 <= rating <= 5). Re-plan triggers on any rating change.

### TR-FR-03 — Time-budget capture (maps PRD FR-03)

System shall store weekly free hours (decimal) and preferred study windows (days of week + start/end time) per student.

**Technical detail:** Study window stored as JSON array of {day, start, end}; plan scheduler constrained by this.

### TR-FR-04 — Plan generation (maps PRD FR-04)

System shall generate a recovery plan ranking subjects by (low confidence × exam proximity × credit weight) and allocating daily sessions sized to free hours, covering ≥90% of topics before the earliest exam.

**Technical detail:** Synchronous generation responding in < 3s p95. Output: ordered list of {date, subject, topic, duration_minutes}.

### TR-FR-05 — Daily view & check-in (maps PRD FR-05)

System shall expose today's sessions with topic, duration, and status; allow check-in as complete / partial / skip with optional note; persist and recompute adherence.

**Technical detail:** Check-in record: {session_id, status, note, submitted_at}. Adherence = completed_sessions / scheduled_sessions over rolling 7 days.

### TR-FR-06 — Adaptive re-planning (maps PRD FR-06)

System shall re-rank remaining topics on check-in or new mock score; flag "at risk" when projected coverage < 80%.

**Technical detail:** Re-plan runs synchronously on score/check-in write, responding in < 2s. At-risk flag computed from coverage projection.

### TR-FR-07 — Mock-test score entry (maps PRD FR-07)

System shall accept manual mock-test scores per subject/topic; maintain score history and trend; update confidence weights accordingly.

**Technical detail:** Score record: {student_id, topic_id, score out of 100, test_date}. Confidence auto-adjusted: score < 40% lowers confidence by 1; score ≥ 80% raises by 1 (clamped 1–5).

### TR-FR-08 — Progress dashboard (maps PRD FR-08)

System shall provide weekly metrics: coverage %, adherence %, weak topics, projected readiness per subject.

**Technical detail:** Dashboard endpoint aggregates check-ins, plan coverage, and latest scores; responds < 2s.

### TR-FR-09 — Authentication & authorization (supports all FR)

System shall authenticate students via email/password or OAuth; issue short-lived access tokens and rotating refresh tokens; enforce student-scoped data access.

**Technical detail:** Access token TTL ≤ 24h; refresh token rotation on use; role-based access (student, mentor-readonly, admin).

---

## 4. Non-functional Requirements

| ID | Category | Requirement | Target |
|---|---|---|---|
| TR-NFR-01 | Performance | Page load (LCP) on Slow 3G | < 2.0s |
| TR-NFR-02 | Performance | Plan generation API p95 | < 3.0s |
| TR-NFR-03 | Performance | Dashboard API p95 | < 2.0s |
| TR-NFR-04 | Reliability | Uptime during pilot window | ≥ 99% |
| TR-NFR-05 | Security | Student data isolation | Zero cross-student access |
| TR-NFR-06 | Security | PII handling | Anonymized exports only; no PII in logs |
| TR-NFR-07 | Accessibility | WCAG 2.1 AA conformance | 0 critical violations |
| TR-NFR-08 | Responsiveness | Viewport 360px–1440px | No horizontal scroll |
| TR-NFR-09 | Data | Retention & deletion | 90 days post-pilot; on-request delete |
| TR-NFR-10 | Observability | Error tracking & alerting | Alerts within 1 min of 5xx spike |

---

## 5. Data Model

```sql
Table: students
  id              UUID PK
  email           VARCHAR(255) UNIQUE NOT NULL
  password_hash   VARCHAR(255) NOT NULL
  weekly_free_hours DECIMAL(4,1) NOT NULL DEFAULT 10
  study_windows   JSONB NOT NULL DEFAULT '[]'
  created_at      TIMESTAMPTZ DEFAULT now()
  updated_at      TIMESTAMPTZ DEFAULT now()

Table: subjects
  id              UUID PK
  student_id      UUID FK → students(id) ON DELETE CASCADE
  name            VARCHAR(100) NOT NULL
  exam_date       DATE NOT NULL
  credits         INTEGER NOT NULL CHECK (credits > 0)
  prior_grade     VARCHAR(10)
  created_at      TIMESTAMPTZ DEFAULT now()

Table: topics
  id              UUID PK
  subject_id      UUID FK → subjects(id) ON DELETE CASCADE
  name            VARCHAR(100) NOT NULL
  confidence      SMALLINT NOT NULL CHECK (confidence BETWEEN 1 AND 5)
  is_default      BOOLEAN DEFAULT false

Table: plans
  id              UUID PK
  student_id      UUID FK → students(id)
  generated_at    TIMESTAMPTZ DEFAULT now()
  version         INTEGER NOT NULL DEFAULT 1

Table: plan_sessions
  id              UUID PK
  plan_id         UUID FK → plans(id) ON DELETE CASCADE
  date            DATE NOT NULL
  subject_id      UUID FK → subjects(id)
  topic_id        UUID FK → topics(id)
  duration_min    INTEGER NOT NULL CHECK (duration_min > 0)
  sequence        INTEGER NOT NULL

Table: check_ins
  id              UUID PK
  session_id      UUID FK → plan_sessions(id)
  status          VARCHAR(20) NOT NULL CHECK (status IN ('complete','partial','skip'))
  note            TEXT
  submitted_at    TIMESTAMPTZ DEFAULT now()

Table: mock_scores
  id              UUID PK
  student_id      UUID FK → students(id)
  topic_id        UUID FK → topics(id)
  score           INTEGER NOT NULL CHECK (score BETWEEN 0 AND 100)
  test_date       DATE NOT NULL
  recorded_at     TIMESTAMPTZ DEFAULT now()
```

Indexes: subjects(student_id, exam_date); topics(subject_id); plan_sessions(plan_id, date); check_ins(session_id); mock_scores(student_id, topic_id).

---

## 6. API Specification

REST over HTTPS. JSON request/response. Auth via Bearer JWT in Authorization header.

| Endpoint | Method | Description | Auth |
|---|---|---|---|
| /auth/register | POST | Student signup | None |
| /auth/login | POST | Issue access + refresh tokens | None |
| /auth/refresh | POST | Rotate access token | Refresh token |
| /subjects | GET/POST | List or create backlog subjects | Student |
| /subjects/:id | GET/PUT/DELETE | Subject CRUD | Student (owner) |
| /topics | GET/PUT | Topic list; update confidence | Student (owner) |
| /time-budget | GET/PUT | Free hours and study windows | Student |
| /plans/generate | POST | Trigger plan generation | Student |
| /plans/:id | GET | Retrieve plan with sessions | Student (owner) |
| /check-ins | POST | Record session check-in | Student |
| /mock-scores | GET/POST | Mock-test score entry | Student |
| /dashboard | GET | Weekly metrics per subject | Student |
| /admin/export | GET | Anonymized cohort metrics | Admin |

### Example: plan generation response

```json
{
  "plan_id": "a1b2c3d4-...",
  "generated_at": "2025-11-01T09:00:00Z",
  "sessions": [
    { "date": "2025-11-02", "subject": "Mathematics", "topic": "Calculus - Limits", "duration_min": 45, "sequence": 1 },
    { "date": "2025-11-02", "subject": "Physics", "topic": "Mechanics", "duration_min": 45, "sequence": 2 }
  ],
  "coverage_pct": 92,
  "at_risk_subjects": ["Chemistry"]
}
```

---

## 7. Plan-Generation & Adaptive Algorithm

### Subject priority score

```
priority = (6 - confidence_avg) * exam_proximity_weight * credit_weight

exam_proximity_weight = 1 + (days_until_exam_max - days_until_exam) / days_until_exam_max
credit_weight = credits / max_credits_in_student_set
```

- Lower confidence → higher priority (weak topics first).
- Closer exam → higher proximity weight.
- More credits → higher credit weight.

### Session allocation

- Total scheduled minutes per week ≤ student.weekly_free_hours × 60.
- Sessions placed only within student.study_windows.
- Topics scheduled in priority order until coverage ≥ 90% or exam date reached.

### Adaptive re-plan triggers

- Check-in submitted (complete/partial/skip).
- New mock-score recorded.
- Time-budget updated.

### At-risk flag

A subject is flagged "at risk" when projected_coverage < 80% before its exam date.

---

## 8. Security & Privacy

- **Authentication:** JWT access token (TTL ≤ 24h) + rotating refresh token; bcrypt/argon2 password hashing.
- **Authorization:** Every API request validated against student ownership of the resource; mentor and admin roles for read-only/export.
- **Data isolation:** Row-level filtering on student_id in all queries; no cross-student data exposure.
- **PII:** No PII in application logs; anonymized exports only (aggregated metrics, no names/emails/IDs).
- **Transport:** TLS 1.2+ everywhere; HSTS enabled.
- **Retention:** Hard delete student data 90 days after pilot end unless student opts in; on-request deletion honored immediately.

---

## 9. Infrastructure & Deployment

- **Environments:** dev, staging, prod (pilot).
- **CI/CD:** GitHub Actions — lint, test, build, deploy on merge to main.
- **Database migrations:** Version-controlled SQL migrations (e.g., Prisma, Alembic, or Knex).
- **Backups:** Daily automated PostgreSQL backups; 7-day retention.
- **Scaling:** Single region sufficient for pilot (< 500 students); auto-pause on free tiers outside pilot hours if cost-sensitive.

---

## 10. Monitoring & Observability

- **Error tracking:** Sentry or equivalent for frontend/backend 5xx and unhandled exceptions.
- **Uptime:** Synthetic ping on /healthz endpoint every 5 minutes.
- **Metrics:** Plan generation latency, check-in success rate, active students weekly.
- **Alerts:** 5xx error rate > 1% for 5 minutes → notify engineering channel.

---

## 11. PRD → TRD Traceability

| PRD ID | PRD Requirement | TRD ID(s) | TRD Coverage |
|---|---|---|---|
| FR-01 | Backlog capture | TR-FR-01 | Subject CRUD |
| FR-02 | Topic confidence input | TR-FR-02 | Topic + confidence rating |
| FR-03 | Time budget capture | TR-FR-03 | Free hours + study windows |
| FR-04 | Plan generation | TR-FR-04, TR-NFR-01..02 | Scheduling algorithm + performance |
| FR-05 | Daily view & check-in | TR-FR-05 | Sessions + check-ins |
| FR-06 | Adaptive re-planning | TR-FR-06 | Re-plan triggers + at-risk flag |
| FR-07 | Mock-test score entry | TR-FR-07 | Score history + confidence adjustment |
| FR-08 | Progress dashboard | TR-FR-08 | Dashboard metrics API |
| NFR-01..06 | Performance, availability, privacy, a11y, responsive, retention | TR-NFR-01..10 | All NFRs with targets |
| AC-01..07 | PRD acceptance criteria | All TR-FR / TR-NFR | Verified via QA test plan |

---

*Technical Requirements Document · Backlog Recovery Platform · v1.0 · Derived from PRD v1.0*
