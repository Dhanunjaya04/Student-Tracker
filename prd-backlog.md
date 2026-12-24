# Personalized Academic Backlog Recovery Platform — PRD

**Status:** Draft for review  
**Version:** 1.0  
**Owner:** Product  
**Audience:** Students with ≥2 active backlogs  
**Pilot target:** One semester, one college

---

## Contents

1. [Problem](#1-problem)
2. [Objective & Success Metrics](#2-objective--success-metrics)
3. [Frozen Scope (v1)](#3-frozen-scope-v1)
4. [What Users Do](#4-what-users-do)
5. [Requirements](#5-requirements)
6. [Acceptance Criteria](#6-acceptance-criteria)
7. [Pilot Plan](#7-pilot-plan)
8. [Readiness Checklist](#8-readiness-checklist)

---

## 1. Problem

Students with multiple backlogs face a compounding problem: each missed subject has its own syllabus, exam date, and difficulty, and the student must clear all of them while also keeping up with current coursework. Today they manage this with ad-hoc notes, WhatsApp groups, and panic revision the week before exams.

### Pain points

| Pain point | Description |
|---|---|
| Fragmented tracking | No single view of which subjects are pending, which topics are weak, and when each exam falls. Students lose track of coverage. |
| Generic study plans | Available planners assume equal time per subject. They ignore performance gaps and the student's actual free hours. |
| Poor prioritization | Students over-invest in subjects they like and neglect high-impact weak areas, leading to repeated failures. |
| No feedback loop | After a mock test or revision session, the plan never adapts. The same mistakes repeat across attempts. |

**Core pain:** A student with 3 backlogs and 8 free hours/week has no way to know *what to study today* to maximize the chance of clearing all three.

---

## 2. Objective & Success Metrics

**Objective:** Help students with multiple backlogs create and follow a personalized, time-aware recovery plan that raises their clearance rate on the first attempt.

### Success metrics (pilot)

| Metric | Target | How measured |
|---|---|---|
| First-attempt clearance rate | ≥ 70% | Exam results vs. backlog list |
| Plan adherence | ≥ 60% of scheduled sessions completed | In-app check-ins |
| Time-to-first-plan | < 10 minutes from signup | Funnel analytics |
| Weekly active students | ≥ 50% of pilot cohort | DAU/WAU |
| Student-reported confidence | ≥ 4.0 / 5.0 | End-of-pilot survey |

### Non-goals

- Not a full LMS or course platform.
- Not a replacement for faculty advising.
- Not a content/notes repository (links only).

---

## 3. Frozen Scope (v1)

Scope is frozen to keep the pilot shippable within one semester. Anything not listed here is explicitly out of v1.

### In scope

- Student onboarding: backlog list, performance inputs, free-hours survey.
- Personalized plan generation (subjects → topics → daily sessions).
- Priority ranking by weakness × exam proximity × credit weight.
- Daily/weekly schedule view with check-ins.
- Progress tracking and adaptive re-planning.
- Mock-test score ingestion (manual entry).

### Out of scope (v1)

- AI-generated study content / notes.
- Live classes or tutor matching.
- Payment, subscriptions, or monetization.
- Multi-institution / multi-tenant admin.
- Mobile native apps (web responsive only).
- Automated grade import from university systems.

> Scope changes require a written change note and re-approval before pilot kickoff.

---

## 4. What Users Do

### Primary persona — "Riya, 3rd-year, 4 backlogs"

Struggles to balance current semester with backlog prep. Has ~10 free hours/week. Needs to know what to study today.

### Core user flows

1. **Onboard (≤ 10 min):** Sign up → add backlog subjects (name, exam date, credits) → rate confidence per topic (1–5) → set weekly free hours and preferred study windows.
2. **Receive plan:** System generates a prioritized plan: subjects ranked, topics ordered, daily sessions sized to free hours.
3. **Execute daily:** Open app → see today's sessions → mark complete / skip / partial → log mock-test scores.
4. **Adapt:** Plan re-prioritizes based on completed sessions and new scores; surfaces "at risk" subjects.
5. **Review:** Weekly dashboard of coverage %, weak topics, projected readiness.

### Secondary actors

- **Mentor/Faculty (read-only):** Views cohort progress, flags at-risk students.
- **Admin (pilot):** Manages cohort, exports anonymized metrics.

---

## 5. Requirements

### Functional requirements

| ID | Title | Description |
|---|---|---|
| FR-01 | Backlog capture | Student can add/edit/remove backlog subjects with name, exam date, credits, and prior grade. |
| FR-02 | Topic confidence input | Student rates confidence (1–5) per topic within each subject; can import a default topic list per subject. |
| FR-03 | Time budget capture | Student sets weekly free hours and preferred study windows (days + time ranges). |
| FR-04 | Plan generation | System ranks subjects by (low confidence × exam proximity × credit weight) and allocates daily sessions sized to free hours, prioritizing weak topics first. |
| FR-05 | Daily view & check-in | Today's sessions shown with topic, duration, and status; student marks complete/partial/skip with optional note. |
| FR-06 | Adaptive re-planning | On check-in or new mock score, re-rank remaining topics; flag subjects at risk of incomplete coverage. |
| FR-07 | Mock-test score entry | Student enters subject/topic scores; system updates confidence weights accordingly. |
| FR-08 | Progress dashboard | Weekly view: coverage %, adherence %, weak topics, projected readiness per subject. |

### Non-functional requirements

| ID | Requirement | Target |
|---|---|---|
| NFR-01 | Performance | Page load < 2s; plan gen < 3s on 3G |
| NFR-02 | Availability | 99% uptime during pilot |
| NFR-03 | Privacy | Student data private; no sharing without consent; anonymized exports only |
| NFR-04 | Accessibility | WCAG 2.1 AA; keyboard navigable |
| NFR-05 | Responsiveness | Usable on phone (≥ 360px) and desktop |
| NFR-06 | Data retention | 90 days post-pilot unless student opts in |

---

## 6. Acceptance Criteria

A release is accepted only when all of the following hold:

- **AC-01:** A student with ≥ 2 backlogs can complete onboarding and receive a plan in < 10 minutes.
- **AC-02:** Generated plan never exceeds stated weekly free hours and covers ≥ 90% of topics before the earliest exam date.
- **AC-03:** Daily check-in persists and updates adherence metric in real time.
- **AC-04:** Adaptive re-plan triggers on score entry and surfaces at-risk subjects.
- **AC-05:** Dashboard shows coverage, adherence, and readiness per subject.
- **AC-06:** All NFR targets (performance, privacy, a11y, responsiveness) verified by QA checklist.
- **AC-07:** Pilot cohort (≥ 30 students) completes a full 4-week usage cycle with < 5% critical bugs.

---

## 7. Pilot Plan

| Phase | Duration | Activities | Exit criteria |
|---|---|---|---|
| P0 · Prep | 2 weeks | Finalize scope, recruit cohort (≥30), set up infra, seed topic lists for common subjects. | Cohort recruited; env ready. |
| P1 · Onboarding | 1 week | Students onboard; first plans generated; baseline confidence captured. | ≥ 90% cohort onboarded. |
| P2 · Active use | 4 weeks | Daily check-ins, weekly re-plans, mock-test entries, mentor check-ins. | ≥ 50% WAU; adherence tracked. |
| P3 · Exam window | 2 weeks | Students sit backlog exams; results collected. | Results for ≥ 80% cohort. |
| P4 · Retro | 1 week | Analyze metrics, survey, decide scale/iterate/pivot. | Pilot report published. |

### Pilot risks & mitigations

| Risk | Mitigation |
|---|---|
| Low engagement | Weekly mentor nudges + in-app reminders; gamified streaks. |
| Inaccurate time budgets | Allow mid-pilot adjustment; re-plan on change. |
| Scope creep | Frozen scope doc; change-note process. |
| Data privacy | Anonymized exports; consent at signup; 90-day retention. |

---

## 8. Readiness Checklist

### Product
- [ ] Scope frozen & signed off
- [ ] PRD reviewed by stakeholders
- [ ] Acceptance criteria agreed

### Engineering
- [ ] Plan-generation algorithm validated
- [ ] Auth + data model in place
- [ ] Responsive UI passes a11y

### Operations
- [ ] Cohort recruited (≥30)
- [ ] Mentor onboarding done
- [ ] Support channel set up

### Legal / Privacy
- [ ] Consent flow implemented
- [ ] Data retention policy documented
- [ ] Anonymized export verified

> **Go / No-Go:** All four readiness groups must be green before pilot kickoff. Any red item blocks launch.

---

*Personalized Academic Backlog Recovery Platform · PRD v1.0 · Prepared for pilot planning.*
