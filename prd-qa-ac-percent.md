# PRD QA & Acceptance Criteria — Percentage Targets

**Source:** PRD v1.0  
**Coverage:** AC-01…AC-07 + TC-PRD-01…TC-PRD-09  
**Unit:** Percentage (%)  
**Version:** 1.0

---

## Contents

1. [Headline percentage targets](#1-headline-percentage-targets)
2. [PRD acceptance criteria as percentages](#2-prd-acceptance-criteria-as-percentages)
3. [PRD QA test cases as percentage pass rates](#3-prd-qa-test-cases-as-percentage-pass-rates)
4. [QA roll-up scoring](#4-qa-roll-up-scoring)

---

## 1. Headline percentage targets

| Target | Metric |
|---|---|
| ≥ 90% | Students completing onboarding & receiving plan |
| ≥ 95% | Plans generated within 10 minutes |
| 100% | Plans respecting weekly free-hours cap |
| ≥ 90% | Topic coverage before earliest exam |
| ≥ 99% | Check-ins persisting & updating adherence |
| 100% | Score entries triggering adaptive re-plan |
| ≥ 95% | Dashboard metrics visible & correct |
| ≥ 95% | QA test cases passing (zero critical bugs) |

---

## 2. PRD acceptance criteria as percentages

| ID | Acceptance criterion | Target | Pass threshold | Fail if below |
|---|---|---|---|---|
| AC-01 | Students with ≥2 backlogs completing onboarding and receiving a plan | ≥ 90% | ≥ 90% | < 90% |
| AC-01 (time) | Onboarding-to-plan completed within 10 minutes | ≥ 95% | ≥ 95% | < 95% |
| AC-02 | Generated plans never exceeding stated weekly free hours | 100% | 100% | < 100% |
| AC-02 | Topic coverage before earliest exam date | ≥ 90% | ≥ 90% | < 90% |
| AC-03 | Daily check-ins persisting and updating adherence in real time | ≥ 99% | ≥ 99% | < 99% |
| AC-04 | Score entries triggering adaptive re-plan | 100% | 100% | < 100% |
| AC-04 | At-risk subjects surfaced when projected coverage < 80% | 100% | 100% | < 100% |
| AC-05 | Dashboard metrics (coverage, adherence, readiness) visible and correct | ≥ 95% | ≥ 95% | < 95% |
| AC-06 | Non-functional requirements passing QA checklist | 100% | 100% | < 100% |
| AC-07 | Pilot cohort completing full 4-week cycle | ≥ 80% | ≥ 80% | < 80% |
| AC-07 | Critical bugs during pilot cycle | < 5% | ≥ 95% clean | ≥ 5% critical |

---

## 3. PRD QA test cases as percentage pass rates

| Test case | What is measured | Target pass rate | Pass threshold | Fail if below |
|---|---|---|---|---|
| TC-PRD-01 | Backlog add / edit / remove persisting correctly | 100% | 100% | < 100% |
| TC-PRD-02 | Topic confidence ratings persisting and re-ranking plan | 100% | 100% | < 100% |
| TC-PRD-03 | Sessions scheduled within stated free-hours windows | 100% | 100% | < 100% |
| TC-PRD-04 | Plan prioritization correctness (weak × near × high-credit first) | 100% | 100% | < 100% |
| TC-PRD-05 | Daily check-in status persisting across refresh | ≥ 99% | ≥ 99% | < 99% |
| TC-PRD-06 | Adaptive re-plan triggering on score entry | 100% | 100% | < 100% |
| TC-PRD-07 | Mock-test score history and trend recording | 100% | 100% | < 100% |
| TC-PRD-08 | Dashboard coverage / adherence / readiness metrics correct | ≥ 95% | ≥ 95% | < 95% |
| TC-PRD-09 | End-to-end onboarding completed within 10 minutes | ≥ 95% | ≥ 95% | < 95% |

---

## 4. QA roll-up scoring

| Component | Weight | Target score | Pass if |
|---|---|---|---|
| Acceptance criteria (AC-01…AC-07) | 60% | ≥ 90% | ≥ 90% |
| QA test cases (TC-PRD-01…09) | 30% | ≥ 95% | ≥ 95% |
| Zero critical bugs in pilot | 10% | 100% clean | 100% |
| **Overall QA score** | **100%** | **≥ 93%** | **≥ 93%** |

### Sign-off rule

Pilot launch is approved only when the **overall QA score is ≥ 93%** and no single acceptance criterion falls below its individual fail threshold. Any criterion at 0% or any critical bug rate ≥ 5% blocks launch regardless of the average.

---

*PRD QA & Acceptance Criteria — Percentage Targets · v1.0*
