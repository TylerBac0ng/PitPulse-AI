# PitPulse AI — Project Charter

CS 4800.02 · Fall 2026 | PM deliverable | MVP v0.2.0

**Baseline:** Business Plan, SRS FR-01–FR-13 / NFR-01–NFR-12, Use Case Specification UC-01–UC-11, Architecture Specification, and repository `main` at `b7e0b4b926215fb27af804a07b79360b5a2c0d5d` (reviewed December 10, 2026). This charter consolidates the original plan; it is not a record of actual hours or stakeholder approval.

## 1. Purpose and business need

Formula 1 fans, students and analysts can access historical race information, but comparing telemetry, tire performance and pit strategy often requires separate tools or custom scripts. PitPulse AI provides one customer-facing web application for understanding what happened in a race and estimating how a different pit strategy might change race time. It is an unofficial educational project, not a professional race-engineering prediction system.

## 2. Objectives and success criteria

- Provide a complete workflow from historical session selection to dashboard, lap/telemetry comparison, tire/stint analysis and alternative strategy evaluation.
- Use historical F1 data when available, and visibly distinguish fictional demo data from historical data.
- Return explainable and repeatable estimated time differences, rather than guaranteed finishing positions.
- Maintain a modular React/FastAPI architecture and verify all 13 functional and 12 non-functional requirements against the SRS.
- Deliver source code, project documentation, test evidence, build/run instructions and release notes.

Acceptance requires the core workflow to run, no unresolved blocking defects, all critical calculation tests passing, and the SRS quantitative targets satisfied or exceptions explicitly accepted. See [Test Case Specification](Test_Case_Specification.md).

## 3. Scope

| In scope | Out of scope |
|---|---|
| Historical session and driver selection; session overview; lap timing; telemetry overlays | Live telemetry and real-time race tracking |
| Tire compounds, stints, degradation trends and pit timing | Full tire-physics, traffic or safety-car simulation; weather prediction |
| Basic what-if strategy, earlier/later pit timing, estimated time delta and recommendation | Guaranteed finishing-position prediction or professional race-engineering accuracy |
| Filtering, missing-data handling, cached sessions, JSON export | Accounts, admin portal, chatbot, social features, other racing series |

PostgreSQL, saved scenarios and richer reporting are deferred in the implemented MVP; file-based caching is sufficient for the current design subject to verification of NFR-12. No new features are authorized by this charter.

## 4. Stakeholders and responsibilities

| Role | Responsibility |
|---|---|
| Project Manager (PM) | Scope, schedule, backlog, risks, release readiness |
| Business Analyst (BA) | Requirements, use cases, activity diagrams, domain model |
| Developer (DEV) | Architecture, implementation, data adapters, integration, build |
| Quality Assurance (QA) | Test strategy, traceability, execution and defect reporting |
| Instructor / mentor | Academic review, feedback, acceptance guidance |
| End User | Student, educator, racing analyst, creator, sim racer or fan; feedback on usability |

Role-to-person assignments and formal approvals must be confirmed by the team. The original business plan divides work into Data & Telemetry and Strategy & Platform workstreams; the roles above can overlap within those workstreams.

## 5. Planned schedule and effort

| Sprint | Weeks | Milestone | Rough team-hours |
|---|---|---|---:|
| 1: Foundation | 1–4 | Working session selection, data adapter/cache and basic dashboard | 62 |
| 2: Analytics | 5–8 | Telemetry overlays, lap comparison, stint analysis, basic strategy simulator | 90 |
| 3: Hardening | 9–12 | Undercut/overcut, recommendations, integration, QA, final documentation | 86 |
| Total | 12 | Final demo and deliverables | 238 |

Estimates are the sum of the original backlog (approximately 240 team-hours); they are not actual effort. No financial budget was established in the source documents. The project uses open-source tools and local development; any external hosting or data-access costs require team approval.

## 6. Constraints, dependencies and risks

| Risk / constraint | Response |
|---|---|
| Historical telemetry, compound or sector data unavailable | Source-specific availability flags; lap-only analysis; labeled demo fallback |
| Slow initial session load | Reuse processed session cache; separately verify warm/cold timings |
| Strategy estimates mistaken for predictions | Display assumptions and estimated outcomes; limit claims |
| Schedule / feature creep | Prioritize SRS; defer features outside the 12-week MVP |
| Incomplete verification evidence | Run automated suites and manual SRS tests; record actual outcomes and unresolved defects |
| Source licensing or credentials | Keep secrets out of version control; educational use; follow source terms |

## 7. Governance and acceptance

SRS controls MVP scope when earlier documents disagree. Proposed changes are reviewed for impact on schedule, requirements, architecture and QA before implementation. PM coordinates release readiness; BA verifies scope; DEV confirms build; QA records results. The instructor's submission requirements control final acceptance. Team names, actual approval and final QA sign-off are not inferred.
