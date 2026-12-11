# PitPulse AI — Test Case Specification

QA deliverable | MVP v0.2.0 | Baseline: `b7e0b4b926215fb27af804a07b79360b5a2c0d5d`

Source of acceptance criteria: [Software Requirements Specification](Software_Requirements_Specification.docx), [Use Case Specification](Use_Case_Specification.docx), README and existing backend/frontend test files. The test IDs below are new documentation identifiers; they do not imply that a new automated test has been added or run. See [Test Results Summary](Test_Results_Summary.md) for execution status.

## 1. Test strategy / approach

Use risk-based verification: prioritize correctness of historical data, deterministic strategy calculations, valid selections, graceful partial-data behavior and the complete user journey. Use the fictional Demo Grand Prix for repeatable offline tests, the limited-data demo for error paths, mocked historical adapters for normalization tests, and a real historical session for source validation. Demo data verifies behavior but cannot establish historical-source accuracy or availability.

| Level | Approach | Existing evidence source |
|---|---|---|
| Unit | Pure lap, stint, telemetry and strategy functions; formatting and frontend validation | `backend/tests/test_analytics.py`, `test_strategy.py`, `frontend/src/__tests__/app.test.jsx` |
| Integration | FastAPI endpoints, adapter normalization, fallback, cache and request validation | `backend/tests/test_api.py`, `test_data_adapters.py`, `test_analytics.py`, `test_strategy.py` |
| UI component | React routing/guard, active context, validation and export using mocked responses | `frontend/src/__tests__/app.test.jsx` |
| System / acceptance | Browser connected to running backend, actual selection-to-result flow, data checks and downloads | Manual cases below; record evidence during execution |
| Non-functional | Timed UI and cache trials, user testing, browser compatibility, layout, reliability and build | SRS NFR-01–12; manual cases and actual test reports |

No new production features or testing frameworks are required. The full FastF1 archive path needs suitable data access; missing access is a blocker for that verification, not a passing test.

## 2. Test plan

### 2.1 Environment and setup

- Record tested commit, OS, Python/Node versions, browser versions, date and tester.
- Install dependencies using the README or [Build & Deployment Instructions](Build_Deployment_Instructions.md).
- Start the API at `127.0.0.1:8010` and frontend at `localhost:5173`. Confirm `/api/health` returns `{"status":"ok"}`.
- Use `Demo (offline) → PitPulse Demo Grand Prix → Race → MOR vs COS` for the primary path. Use the limited-data demo for missing telemetry and compounds. The historical trial uses a completed supported race such as 2023 Bahrain, subject to source access.
- Use an isolated QA cache directory for cache trials; never delete user data or credentials. Disable network only for explicit offline/fallback cases.

### 2.2 Entry, order and exit criteria

Entry: correct revision checked out, dependencies installed, demo dataset present and test environment recorded. Execute automated tests and build first, then full demo workflow, failure paths and historical checks, followed by NFR measurements. Re-run failed cases after fixes and regression-test affected requirements. Final acceptance: 100% critical calculation tests pass (NFR-11); no blocking defects; each SRS acceptance target demonstrated or recorded as an unresolved exception for instructor/team review. A mocked or skipped test is not a real-data pass.

### 2.3 Responsibilities and evidence

QA runs and records cases; DEV fixes defects and supplies a reproducible environment; BA checks requirement coverage; PM reviews open issues and release readiness. Store test command outputs, screenshots, manual observations and timings under `docs/qa/` or link to equivalent evidence. For each defect record ID, case, environment, steps, expected/actual behavior, severity, status and retest outcome. Severity: blocker (cannot run/core flow unavailable), major (wrong calculations or key functionality), minor (non-blocking UI/documentation). Do not claim final acceptance from README test counts alone.

## 3. Functional test cases

All cases are initially **Not run** for this QA report. Unless a row specifies otherwise, start with the demo session and a running frontend/backend. Expected results are specifications or known fixture assertions, not observed execution results.

| ID | Requirement / use case | Input and procedure | Expected result / pass condition |
|---|---|---|---|
| F01 | FR-01, UC-01 | Open selector, choose Demo, round 1, Race, MOR/COS, Load Analysis | Overview opens; active session and both drivers match; optional second driver can be omitted |
| F02 | FR-02 | Load 2023 Bahrain Race, VER/ALO with online data enabled | Genuine historical source identified, lap/pit data normalized; full telemetry/sectors/compounds shown only if available; fallback explicitly distinguished. Historical retrieval cannot pass on demo fallback alone |
| F03 | FR-03, UC-02 | Load demo and inspect overview | Driver summaries, best laps, lap trend and pit counts display. MOR pit laps 17 and 39 in fixture; active session clearly identified |
| F04 | FR-04, UC-03 | Inspect lap trend and compare MOR/COS; choose lap 10 for both | Both lap times and signed difference agree with fixture; no missing values converted to zero |
| F05 | FR-05, UC-04 | Open Telemetry; compare MOR lap 10 and COS lap 10; switch Speed, Throttle, Brake, RPM, Gear | Overlay channels have matching distance grid; units/legend clear, channel changes update chart |
| F06 | FR-06, UC-05 | Compare two distinct drivers/laps, then compare one lap with itself | Both series display; same-lap comparison produces zero delta within rounding; lap-end and mini-sector deltas reconcile with timing |
| F07 | FR-07, UC-06 | Open Tires & Stints for MOR; view all stints then filter Stint 1 | Fixture: SOFT laps 1–17, MEDIUM 18–39, HARD 40–52; degradation trend reflects calculation; filter updates visible data |
| F08 | FR-08, UC-07 | Inspect overview/stint pit markers and Strategy Lab baseline | Actual pit laps 17/39 and compound sequence S/M/H agree across screens |
| F09 | FR-09, UC-08 | Run identical actual plan [17,39], S/M/H; then alter first stop to 14 | Actual plan gives zero modeled delta; modified plan returns a finite estimate, actual/alternative details and assumptions |
| F10 | FR-10, UC-09 | Run Undercut [14,39] and Overcut [20,39] with S/M/H, then try invalid undercut [18,39] | Both valid earlier/later plans yield estimates relative to actual; invalid direction rejected. No rival-position prediction claimed |
| F11 | FR-11, UC-10 | Open comparison after valid simulation | Estimated time difference, breakdown, warnings and explanation consistent with model output; estimate label visible |
| F12 | FR-12 | Switch driver, lap, stint and channel, then adjust strategy sliders | Selected controls update within current workflow; session persists; outdated results are identified/reset rather than silently reused |
| F13 | FR-13 | Load limited-data demo; inspect Telemetry and Tires; attempt invalid strategy | Missing telemetry clearly explained; available timing remains usable; unknown compounds marked; invalid input blocked/readable |
| F14 | UC-11 | After simulation choose Export Results; open downloaded JSON | JSON contains selected session/source, summaries, stints and current scenario if available; state unchanged; no new simulation triggered |
| F15 | FR-02, FR-13 | Force historical source unavailable using offline test configuration; request real session directly through API | Clearly labeled demo fallback with requested-session reason; no historical data invented; demo drivers identified |
| F16 | FR-02, FR-05–08 | With legitimate full-archive access, load a supported race and compare real laps/stints | Source is historical full archive, available telemetry and compounds match source. If access is unavailable record Blocked, not Pass |

For F06 same-lap test, the API accepts the same driver/lap on both sides; use the direct API if the browser selection controls restrict identical choices. The fixture values in F03/F07 are from the existing tests, not real F1 statistics.

## 4. Non-functional test cases (exact SRS thresholds)

| ID | SRS | Procedure / sample | Acceptance criterion |
|---|---|---|---|
| N01 | NFR-01 Performance | Warm a representative **historical** session cache; measure from Load Analysis action to visible dashboard readiness, 20 runs; record seconds each | At least 18 of 20 complete within 5 seconds |
| N02 | NFR-02 Responsiveness | After loading session, time 30 driver/lap/stint/channel filter changes from action to settled visible result; use a mix of controls | At least 27 of 30 within 2 seconds |
| N03 | NFR-03 Reliability | Execute 50 consecutive standard valid actions across overview, telemetry, tires, simulation, navigation and export; log success and crash count | Zero crashes and at least 49 of 50 successful operations |
| N04 | NFR-04 Data Accuracy | Check 25 displayed values (e.g. 10 lap times, 5 sector values, 4 stint/compound values, 3 pit values, 3 telemetry values where available). Record source row or documented calculation, expected/displayed, units and rounding | 25 of 25 match underlying source or documented calculation; label demo separately and do not use it as proof of historical-source accuracy |
| N05 | NFR-05 Consistency | Same session/driver and identical scenario [14,39], S/M/H, undercut, executed 10 times; compare simulation result payloads excluding non-result metadata only if justified | All 10 outputs identical; report any field differences |
| N06 | NFR-06 Usability | Recruit 5 first-time users; without assistance ask each to select a race, compare two drivers, inspect tires/stints, run a strategy; record completion | At least 4 of 5 complete all four tasks independently |
| N07 | NFR-07 Compatibility | Record versions of Chrome, Firefox and Edge; run session selection, overview, telemetry, tires, simulation, comparison and export in each | All core functions pass in all three without blocking defects |
| N08 | NFR-08 Responsive layout | At 1024, 1366, 1440, 1920 px and during resize across the range, inspect each core page, controls, charts and tables | All core elements accessible, no overlapping or clipped primary content |
| N09 | NFR-09 Error handling | Execute the 10 predefined cases E01–E10 below; record user-visible message and app state | 10 of 10 readable error/unavailable messages; no crash |
| N10 | NFR-10 Maintainability | Inspect data/API, analytics/strategy and UI modules; install, start both services, run frontend build, inspect critical errors | Clear layer separation and zero unresolved critical build/run errors |
| N11 | NFR-11 Testability | Review coverage of critical calculation functions and run existing suites; record actual pass/fail/skip and critical-function mapping | At least 80% of critical calculation tests pass before each sprint review; 100% before final delivery |
| N12 | NFR-12 Cache efficiency | Use a completed historical session and isolated processed cache; repeat 10 cold/warm pairs in same environment. Reset memory and processed/HTTP cache for cold trial as appropriate; verify second response `cached: true`; record both durations | Second request uses project cache and is faster than first in at least 9 of 10 trials |

N01 and N12 must use real historical data, not the instant seeded demo. If a historical source cannot be reached, mark Blocked and report the reason. A file-cache correctness test is useful evidence but not sufficient to meet the timing threshold.

### Error cases for N09

| ID | Input / setup | Expected response |
|---|---|---|
| E01 | Load request with round 0 | Validation 422 with actionable message |
| E02 | Load request with missing Driver A | Readable required-field error |
| E03 | Select unknown driver XYZ via API | Invalid selection, available drivers/next action |
| E04 | Select MOR as both drivers | Reject duplicate drivers or prevent invalid submission with explanation |
| E05 | Demo round 1, Qualifying | Session unavailable message, direct user to Race |
| E06 | Limited-data demo, telemetry request | Partial timing result, telemetry unavailable message |
| E07 | Request DUA lap 50 vs COS lap 10 in demo round 1 | Invalid lap message and usable lap range |
| E08 | Submit pits [30,20] | Validation: stop 2 must occur after stop 1 |
| E09 | Submit pits [20,21] | Validation: minimum interval of 3 laps |
| E10 | Request an unloaded session key / analysis screen without active session | API instructs load session; UI guard/selection recovery rather than crash |

API-only invalid inputs can be sent via FastAPI Swagger (`/docs`). For NFR-09 record the corresponding browser-visible error or use an integration setup that exposes the response to the UI; an API assertion alone is partial evidence of user-facing handling.

## 5. Requirement-to-test traceability matrix

Existing automated evidence references are file stems and exact backend test names where available. Frontend descriptions refer to test groups in `app.test.jsx`. Coverage is planned or present in source, not an execution pass.

| Requirement | Formal case(s) | Existing automated evidence / additional verification |
|---|---|---|
| FR-01 | F01, E01–05 | `test_api.py::test_demo_events_and_drivers`, `test_load_demo_overview_payload`; UI navigation group |
| FR-02 | F02, F15, F16 | `test_data_adapters.py::test_timing_session_normalization`, `test_network_failure_falls_back_to_demo`; real source checks required |
| FR-03 | F03 | `test_api.py::test_load_demo_overview_payload`; UI active session test |
| FR-04 | F04, F06 | `test_analytics.py::test_valid_telemetry_comparison`; browser trend/values check |
| FR-05 | F05, F16 | `test_analytics.py::test_valid_telemetry_comparison`, `test_compare_handles_missing_channel` |
| FR-06 | F06 | `test_analytics.py::test_valid_telemetry_comparison`; same-lap and UI verification |
| FR-07 | F07 | `test_analytics.py::test_stint_values_for_known_strategy`, `test_degradation_fit_recovers_known_slope` |
| FR-08 | F08 | `test_strategy.py::test_baseline_endpoint`; `test_api.py::test_load_demo_overview_payload` |
| FR-09 | F09, E08–09 | `test_strategy.py::test_unchanged_plan_has_zero_delta`, `test_strategy_validation` |
| FR-10 | F10 | `test_strategy.py::test_strategy_validation`, `test_identical_inputs_give_identical_results`; frontend strategy validation group |
| FR-11 | F11 | `test_strategy.py::test_result_is_labelled_estimate`; compare screen manual check |
| FR-12 | F12, N02 | `test_api.py::test_overview_switch_drivers`; frontend navigation group; full UI filter checks |
| FR-13 | F13, F15, E01–10 | `test_analytics.py::test_missing_telemetry_returns_lap_only_comparison`, `test_missing_compound_is_reported_unknown`; `test_api.py::test_real_season_falls_back_to_labelled_demo_data` |
| UC-11 (export) | F14 | `app.test.jsx` export group; actual download manual check |
| NFR-01 | N01 | Timing trial required |
| NFR-02 | N02 | Timing trial required |
| NFR-03 | N03 | 50-action reliability run required |
| NFR-04 | N04, F02, F16 | `test_data_adapters.py::test_timing_session_normalization`; `test_analytics.py::test_degradation_fit_recovers_known_slope`; 25-value check required |
| NFR-05 | N05 | `test_strategy.py::test_identical_inputs_give_identical_results` compares two; ten-run check required |
| NFR-06 | N06 | 5-user study required |
| NFR-07 | N07 | Three-browser verification required |
| NFR-08 | N08 | Browser layout verification required |
| NFR-09 | N09, E01–10 | `test_api.py`, `test_analytics.py`, `test_strategy.py`; UI verification required |
| NFR-10 | N10 | Source-layer inspection and actual build/run required |
| NFR-11 | N11 | Existing backend calculation tests and frontend suite; actual execution required |
| NFR-12 | N12 | `test_data_adapters.py::test_processed_cache_round_trip`; 10 timed pairs required |

Use this matrix with the results summary. No requirement should be marked verified merely because its implementation or a test file exists.
