# PitPulse AI — Release Notes

## v0.2.0 — Initial Functional MVP

**Documentation date:** December 10, 2026  
**Reviewed source revision:** `b7e0b4b926215fb27af804a07b79360b5a2c0d5d`  
**Status:** application code unchanged from the reviewed revision. Verified on December 11, 2026: 61/61 backend tests, 14/14 frontend tests, production build, demo workflow in Chrome, and E01–E10 error handling. Open items (historical-data timings and accuracy, usability study, Firefox/Edge) are listed in the [Test Results Summary](docs/Test_Results_Summary.md). No Git tag or GitHub Release has been created.

### Features in this release

- Historical F1 season/event/session and driver selection with race overview, lap timing and pit markers.
- Driver/lap telemetry overlay with available speed, throttle, brake, RPM and gear channels, running time delta and mini-sector analysis.
- Tire compounds, stints, fuel-corrected pace/degradation trends and historical pit strategy where source data permits.
- Deterministic what-if strategy simulator with earlier/later pit timing, compound options where known, actual-versus-alternative estimates, assumptions and warnings.
- Shared analysis context, responsive desktop-first UI, readable validation and partial-data states.
- Historical data adapters, memory/JSON session cache, visibly labeled fictional demo/fallback and current-analysis JSON export.
- Backend and frontend automated test suites and documented local setup.

### Known limitations

- README reports that full historical telemetry, sector and compound retrieval depends on archive access and that the full path has not been exercised without credentials. Timing-only data lacks those fields.
- The timing-only path supports Race sessions; Qualifying is unavailable through that path.
- Strategy simulation estimates relative time, not rival position, race finishing order or guaranteed outcomes. Traffic, safety cars, weather and detailed tire physics are not modeled.
- The MVP stores cached sessions in memory and JSON; no PostgreSQL persistence or saved scenario accounts. Export is JSON only.
- Chrome testing is reported in README; formal multi-browser, performance, usability, data-accuracy and cache timing results remain to be collected. See [Test Results Summary](docs/Test_Results_Summary.md).

### Build and demo

Recorded-demo script: [docs/demo/Demo_Script.md](docs/demo/Demo_Script.md).

Follow [README](README.md) and [Build & Deployment Instructions](docs/Build_Deployment_Instructions.md). The offline demo exercises the full workflow with synthetic telemetry; it is not real historical evidence.

### Deferred scope

Live race tracking, accounts, administration, chatbot, social features, other racing series, weather prediction, advanced traffic/safety-car modeling and finishing-position prediction are excluded from the current MVP. PostgreSQL, richer exports, saved scenarios and hosted deployment remain optional future work, not release requirements.
