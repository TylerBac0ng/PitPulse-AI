# PitPulse AI — Demo Recording Script and Walkthrough

CS 4800.02 · Fall 2026 · Recorded demo for the final submission. The instructor asked for this in place of the live demo, which was cancelled because of the weather. Target length: **6–8 minutes**.

> **Before you record:** replace every `[NAME n]` with the team members' real names. The instructor asked that **all team member names be mentioned** in the recording when one person records it.

Every value below comes from the bundled **PitPulse Demo Grand Prix** (a fictional, offline dataset), so the demo plays the same way every time. Screenshots of each step are in [`docs/screenshots/`](../screenshots).

---

## 1. Setup checklist (do this before pressing record)

1. Terminal A, backend:
   ```bash
   cd backend
   source .venv/bin/activate          # Windows: .\.venv\Scripts\Activate.ps1
   python -m uvicorn app.main:app --port 8010
   ```
2. Terminal B, frontend:
   ```bash
   cd frontend
   npm run dev
   ```
3. Open `http://127.0.0.1:8010/api/health` and confirm it shows `{"status":"ok"}`. Then open **http://localhost:5173** in Chrome.
4. Browser window about **1440×900**, zoom 100%. Close unrelated tabs and turn off notifications.
5. Do one practice run, then reload the page so the recording starts on **Select a historical session**.
6. Recorder: OBS, Zoom (record to computer), or Windows Game Bar (`Win+Alt+R`) / macOS `Cmd+Shift+5`. Record the browser window and your microphone.
7. Optional: have the GitHub repo open in a second tab: https://github.com/TylerBac0ng/PitPulse-AI

**If something goes wrong while recording:** the demo data is offline and deterministic. Click **Change Session** → **Load demo: Morgan vs Costa** and carry on from the step you were on.

---

## 2. Script (what to click and what to say)

Timings are approximate. *Italic* lines are narration; **bold** names are what to click.

### 0:00 — Introduction (≈40 s)

On screen: the **Select a historical session** page.

> *"Hi, we're the PitPulse AI team for CS 4800.02: [NAME 1], [NAME 2], [NAME 3] and [NAME 4]. PitPulse AI is a web app for historical Formula 1 race analysis. It brings telemetry comparison, tire and stint analysis, and pit-strategy what-ifs together in one workflow. The frontend is React, the backend is FastAPI, and the historical data comes from the FastF1 library. One note up front: this is historical analysis, not live timing, and the strategy results are clearly labelled as estimates."*

Point at the **Historical race analysis** badge and the sidebar note **Historical analysis only**.

### 0:40 — Session selection, FR-01 / UC-01 (≈30 s)

1. Show the selectors: **Season = Demo (offline)**, **Event = PitPulse Demo Grand Prix**, **Session = Race**, **Driver A = MOR (Alex Morgan)**, **Driver B = COS (Luca Costa)**.

> *"We pick a season, an event, a session and up to two drivers. For a predictable recording we're using our seeded demo race, which is fictional and labelled 'Demo data' on every screen. Real races go through FastF1's historical data service."*

2. Click **Load Analysis**.

### 1:10 — Overview dashboard, FR-03 / FR-04 / FR-08 (≈60 s)

> *"The Overview is the hub. The header keeps the active session and drivers in view on every page."*

- KPI cards: **MOR finished P5, COS P2**. MOR's best lap was **1:32.713**, 0.159 s quicker than COS. Finish gap is **+14.0 s**. Pit stops: **MOR 2 (laps 17 and 39), COS 1 (lap 22)**.
- **Lap-time trend**: dashed lines mark the pit stops. Click the **Gap** toggle to show the cumulative gap, then switch back to **Lap times**.
- Read the insight under the chart: *"On the 45 comparable laps MOR was faster on 32, so why did he finish 14 seconds behind?"*
- **Actual strategy**: MOR ran Soft → Medium → Hard. COS ran Medium → Hard.
- **Data in this session**: an availability flag for each data type (requirement FR-13).

Click **Compare Telemetry →**.

### 2:10 — Telemetry comparison, FR-05 / FR-06 / FR-12 (≈75 s)

> *"Best laps are pre-selected: MOR lap 42 against COS lap 41. The two traces share one distance axis."*

1. Click the channel buttons **Speed → Throttle → Brake → RPM → Gear**, then back to **Speed**.
2. **Running time delta**: *"A rising line means MOR is losing time at that point of the lap."*
3. **Where time is gained or lost**: 20 mini-sectors. Click the **tallest red bar** (around mini-sector 3) and it is highlighted on the speed trace.
4. Read the insight: *"MOR is 0.159 s faster over the lap. He loses most time between about 545 and 823 m and gains most near the end of the lap."*
5. Point at the sector cards: S1 **+0.077 s**, S2 **−0.071 s**, S3 **−0.165 s**.
6. Optional: click **Swap** to show the controls change without leaving the screen (FR-12).

> *"Demo telemetry is synthesised from a simple model of a fictional circuit, and the page says so."*

Click **View Tire Context →**.

### 3:25 — Tires & Stints, FR-07 (≈50 s)

- **Stint timeline**: MOR Soft laps 1–17, Medium laps 18–39, Hard laps 40–52.
- **Stint 1 · Soft** card is labelled **Degrading**: **+0.120 s/lap** and a **+0.94 s** late-stint drop.
- **Pace change vs tyre age**: the red Soft line is the steepest.
- Click the **Stint 1 · Soft** filter, then **All stints** (FR-12).
- Read the **Method** note: *"This is a fuel-corrected straight-line trend from lap times, not a tire-physics model."*

> *"Stint 1 is clearly degrading, so an earlier first stop is worth testing."*

Click **Open Strategy Lab →**.

### 4:15 — Strategy Lab, FR-09 / FR-10 (≈75 s)

> *"On the left is MOR's actual strategy: pit laps 17 and 39 and a race time of 1:21:50.5. Below it are the model inputs fitted from this session's laps. The same inputs always give the same result."*

1. Under **Strategy type**, click **Undercut**. Pit Stop 1 moves from lap 17 to **lap 14**.
2. Click **Run Simulation**.
3. Result card: **0.7 s faster (estimate)**. Estimated race time **1:21:49.8**, delta **−0.7 s**, tyre risk **Low**.

> *"Both plans go through the same deterministic model, and the difference is applied to the real race time. Traffic, safety cars and weather aren't modelled, so we call it an estimate, not a prediction."*

4. Show validation: drag **Pit Stop 2** to a lap before Pit Stop 1. The message reads **"Pit Stop 2 must occur after Pit Stop 1."** and Run Simulation is blocked. Put Pit Stop 2 back to **lap 39**.
5. Optional: choose **Overcut** with Pit Stop 1 on **lap 20** and run it. The result is **≈3.1 s slower**. Then go back to **Undercut** and **Run Simulation** again.

Click **Compare Actual vs Alternative →**.

### 5:30 — Actual vs Alternative + Export, FR-11 / UC-11 (≈50 s)

- Banner: **Alternative strategy: estimated 0.7 s faster**.
- Side-by-side cards: L17 · L39 against L14 · L39.
- **Where the time changes**: *"The alternative drops behind at its earlier stop, then wins the time back on fresher tires."*
- **Estimated delta breakdown**: tyres and pace −0.72 s, pit stops ±0.00 s.
- **Strategy insight** and the **Evidence** cards. Click **Tires & Stints →** in Evidence to show it links back, then use the sidebar to return to **Comparison / Insights**.
- Click **Export results**. A JSON file of the current analysis downloads; open it briefly.

### 6:20 — Error handling and missing data, FR-13 / NFR-09 (≈50 s)

1. **Change Session** → set **Session = Qualifying** → **Load Analysis**. The message reads *"The demo dataset only includes the Race session."*, with what is still available and the next step.
2. Set **Session = Race**, **Event = Demo Grand Prix — Limited Data** → **Load Analysis** → **Telemetry**. The page shows *"Car telemetry is not available for this session"*, but the lap-time and sector comparison still works.
3. Open **Tires & Stints**. Unknown compounds are shown as Unknown rather than invented.

> *"When data is missing we say what's missing, what still works, and what to do next. We never show made-up values."*

### 7:10 — Close (≈30 s)

> *"Quick recap of the engineering: layered React and FastAPI architecture, FastF1 isolated in one adapter, a processed-session cache, and 61 backend plus 14 frontend automated tests, all passing. Known limits: full F1 telemetry for real races needs an F1 archive account, and the strategy model is deliberately simple. All the documentation, the test results and the source code are in our GitHub repo. Thanks for watching. Again, this was [NAME 1], [NAME 2], [NAME 3] and [NAME 4]."*

Optionally show the GitHub repo tab and the `docs/` folder.

---

## 3. Optional: real historical race (only if your network allows it)

On **Season 2023 → Bahrain Grand Prix → VER vs ALO** (or the **Try real race: 2023 Bahrain** button), the first load takes about 5–15 s and later loads come from the cache. Without an F1 archive account the app clearly states that telemetry, sector times and compounds are unavailable, and the lap times, positions and pit stops are real. If the historical service can't be reached, the app shows *"Could not retrieve the 2023 race calendar…"* with a **Use Demo season** button. That is fine to show as an error-handling example, but don't present it as real data. **Rehearse this first; leave it out if it's slow or unavailable on recording day.**

## 4. Submission checklist

- [ ] Recording mentions **every team member's name** (start and end).
- [ ] Video uploaded (Canvas, or YouTube/Drive set to unlisted or "anyone with the link") and the link tested in a private window.
- [ ] GitHub repo is **public**, or the instructor has access: https://github.com/TylerBac0ng/PitPulse-AI
- [ ] Charter role-to-person table filled in (`docs/Project_Charter.md` §4).
- [ ] Deliverables index linked in the submission: `docs/Final_Deliverables_Index.md`.
- [ ] Submitted by **end of day Friday, December 11**.
