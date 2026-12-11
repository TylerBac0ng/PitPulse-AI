# Manual Test Execution Record

Complete this record on the tested release. All blank cells are unmeasured; no default pass is implied. Use the procedure and acceptance criteria in [Test Case Specification](../Test_Case_Specification.md).

| Metadata | Actual value |
|---|---|
| Commit | `b7e0b4b926215fb27af804a07b79360b5a2c0d5d` (code); documentation commit on top |
| Date / tester | 2026-12-11 · automated Playwright/API run prepared with Claude (AI assistant); team review pending |
| OS / hardware | Linux x86-64 container |
| Python / Node | 3.13.18 / 22.23.5 |
| Browser versions | Chrome for Testing 158.0.8127.107 (headless). Firefox/Edge: not run |
| Historical session / source | Demo (seeded). Historical source blocked by network policy |
| Cache configuration | `PITPULSE_CACHE_DIR=/tmp/pp-cache` (isolated) |

## Functional and error cases

| Case | Status | Actual observation | Evidence / defect ID |
|---|---|---|---|
| F01 | Pass | Demo/Race/MOR-COS loaded to Overview | screenshots/01,02 |
| F02 | Blocked | Historical service unreachable; readable error + Use Demo season | screenshots/err_source_unreachable.png |
| F03 | Pass | KPIs, trend, pit laps 17/39 | screenshots/02_overview.png |
| F04 | Not run | | |
| F05 | Pass | Speed overlay, shared distance axis | screenshots/03_telemetry.png |
| F06 | Pass | L42 vs L41, delta −0.159 s reconciles | screenshots/03_telemetry.png |
| F07 | Pass | S 1–17, M 18–39, H 40–52; Stint 1 Degrading | screenshots/04_tires_stints.png |
| F08 | Pass | 17/39 S/M/H consistent across screens | screenshots/02,04,05 |
| F09 | Pass | Actual plan delta 0.0; [14,39] −0.72 s | qa/evidence/api_verification.json |
| F10 | Pass | Undercut −0.7 s; overcut [20,39] +3.06 s | screenshots/06; API |
| F11 | Pass | Estimate label, breakdown, explanation | screenshots/07_actual_vs_alternative.png |
| F12 | Not run | | |
| F13 | Pass | Telemetry unavailable notice; lap/sector usable | screenshots/err_E06, err_F13 |
| F14 | Not run | | |
| F15 | Pass | Fallback reason: historical timing service did not respond | qa/evidence/api_verification.json |
| F16 | Blocked | No archive credentials / network |  |
| E01 | Pass (API) | HTTP 422: Invalid value for 'round': Input should be greater than or equal to 1 | qa/evidence/api_verification.json |
| E02 | Pass (API) | HTTP 422: Invalid value for 'driver_a': Field required | qa/evidence/api_verification.json |
| E03 | Pass (API) | HTTP 422: Driver 'XYZ' did not take part in PitPulse Demo Grand Prix Race. | qa/evidence/api_verification.json |
| E04 | Pass (API) | HTTP 422: Driver A and Driver B are the same driver. | qa/evidence/api_verification.json |
| E05 | Pass (API) | HTTP 404: The demo dataset only includes the Race session. | qa/evidence/api_verification.json |
| E06 | Pass (API) | HTTP 200: {"telemetry_available": false} | qa/evidence/api_verification.json |
| E07 | Pass (API) | HTTP 422: DUA did not complete lap 50 (completed 44 laps). | qa/evidence/api_verification.json |
| E08 | Pass (API) | HTTP 422: Pit Stop 2 must occur after Pit Stop 1. | qa/evidence/api_verification.json |
| E09 | Pass (API) | HTTP 422: Stints must be at least 3 laps long (Pit Stop 1 → 2). | qa/evidence/api_verification.json |
| E10 | Pass (API) | HTTP 404: This session has not been loaded yet (or the server was restarted). | qa/evidence/api_verification.json |

## NFR measurements

### N01 / N02 — Response time

| Trial | N01 dashboard seconds (20) | N02 interaction / seconds (30) |
|---:|---|---|
| 1 |  | |
| 2 |  | |
| 3 |  | |
| 4 |  | |
| 5 |  | |
| 6 |  | |
| 7 |  | |
| 8 |  | |
| 9 |  | |
| 10 |  | |
| 11 |  | |
| 12 |  | |
| 13 |  | |
| 14 |  | |
| 15 |  | |
| 16 |  | |
| 17 |  | |
| 18 |  | |
| 19 |  | |
| 20 |  | |
| 21 | — | |
| 22 | — | |
| 23 | — | |
| 24 | — | |
| 25 | — | |
| 26 | — | |
| 27 | — | |
| 28 | — | |
| 29 | — | |
| 30 | — | |

N01 count ≤5 s: ___ / 20. N02 count ≤2 s: ___ / 30.

### N03 — 50 actions

Record all 50 action outcomes (one per row, grouped below for compactness). S = success; F = failure; C = crash. Attach action sequence and failure observations.

| Action indices | Outcomes in order | Evidence / notes |
|---|---|---|
| 1–5 | | |
| 6–10 | | |
| 11–15 | | |
| 16–20 | | |
| 21–25 | | |
| 26–30 | | |
| 31–35 | | |
| 36–40 | | |
| 41–45 | | |
| 46–50 | | |

Successful actions: ___ / 50. Crashes: ___.

### N04 — Source value verification

| Sample | Field / driver / lap / source | Expected value and unit | Displayed value | Match? |
|---:|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |
| 7 | | | | |
| 8 | | | | |
| 9 | | | | |
| 10 | | | | |
| 11 | | | | |
| 12 | | | | |
| 13 | | | | |
| 14 | | | | |
| 15 | | | | |
| 16 | | | | |
| 17 | | | | |
| 18 | | | | |
| 19 | | | | |
| 20 | | | | |
| 21 | | | | |
| 22 | | | | |
| 23 | | | | |
| 24 | | | | |
| 25 | | | | |

Matches: ___ / 25.

### N05 / N12 — Repeatability and cache trials

| Trial | N05 scenario output identifier / matches first? | N12 cold seconds | N12 warm seconds | Cached flag / faster? |
|---:|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |
| 7 | | | | |
| 8 | | | | |
| 9 | | | | |
| 10 | | | | |

N05 identical outputs: **10 / 10** (hash `8ec36b5d54cc`, delta −0.72 s). N12 cache used and faster: ___ / 10.

### N06 — Usability

| Participant (anonymous) | Race selection | Driver comparison | Tires/stints | Strategy | All independently? |
|---|---|---|---|---|---|
| P1 | | | | | |
| P2 | | | | | |
| P3 | | | | | |
| P4 | | | | | |
| P5 | | | | | |

Completed all four independently: ___ / 5.

### N07 / N08 — Browser and layout checks

Record pass/fail per browser for each core page and attach screenshots or notes. For N08 inspect the listed widths and resize continuously between 1024 and 1920 px.

| Browser / version | Selection | Overview | Telemetry | Tires | Strategy | Comparison / export |
|---|---|---|---|---|---|---|
| Chrome | | | | | | |
| Firefox | | | | | | |
| Edge | | | | | | |

| Width | All controls accessible? | Overlap/clipping? | Evidence |
|---:|---|---|---|
| 1024 | | | |
| 1366 | | | |
| 1440 | | | |
| 1920 | | | |

### N09–N11 — Error, build and test verification

- N09 readable messages: ___ / 10; crashes: ___. Refer to E01–E10 above.
- N10 layer separation verified: ___; backend startup: ___; frontend startup: ___; critical build errors: ___.
- N11 critical calculation functions and tests reviewed: ___; actual passing / total critical tests: ___ / ___; skipped / missing: ___; suite report: ___.

## Final requirement status

| Case | Status | Evidence / observed result |
|---|---|---|
| N01 | Blocked | Needs historical session (demo load 0.15 s, 1 run) |
| N02 | Not run | |
| N03 | Not run | |
| N04 | Not run | |
| N05 | Pass | 10/10 identical simulation payloads |
| N06 | Not run | |
| N07 | Not run | |
| N08 | Not run | |
| N09 | Pass (API), UI partial | E01–E10 readable; E05/E06 verified in browser |
| N10 | Pass | Layers separated; both services started; build OK |
| N11 | Pass | 61/61 backend, 14/14 frontend |
| N12 | Blocked | Needs historical session |

## Defects and release decision

| ID | Case | Severity | Expected / actual | Status / retest |
|---|---|---|---|
| D-01 | Comparison | Minor | Pit spike exceeds chart y-range; top ticks partly hidden | Open |

QA sign-off / exceptions: pending actual execution and team review.
