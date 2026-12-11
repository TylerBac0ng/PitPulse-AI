# PitPulse AI — Demo Recording Script (2 presenters)

CS 4800.02 · Fall 2026 · Recorded demo for the final submission. The instructor asked for this in place of the live demo, which was cancelled because of the weather. Target length: **about 7 minutes**.

| Presenter | Module (from the business plan) | Sections |
|---|---|---|
| **[PERSON A]** | Data & Telemetry | Intro, session selection, Overview, Telemetry, Tires & Stints |
| **[PERSON B]** | Strategy & Platform | Strategy Lab, Actual vs Alternative, Export, error handling, wrap-up |

> **Before you record:** replace `[PERSON A]` and `[PERSON B]` with your real names. The instructor wants **every team member's name** in the recording.

Every value below comes from the bundled **PitPulse Demo Grand Prix**, a fictional dataset that works offline, so the demo plays the same way every time. Screenshots of each step are in [`docs/screenshots/`](../screenshots).

---

## 1. How to record with two people

**Option 1 (easiest): one shared screen on a Zoom/Discord call.** One person runs the app and shares the browser. The other talks over their sections and says "next" or "click X" while the driver clicks. Record the call (Zoom: *Record → Record on this computer*).

**Option 2: each person drives their own half.** Person A records sections 0:00–3:40 and Person B records 3:40–end, on their own machines using the same demo data. Join the two clips in any editor (Clipchamp, iMovie, CapCut). The handoff lines below make the cut sound natural.

**Setup on the machine that runs the app:**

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
3. Open `http://127.0.0.1:8010/api/health` and check that it shows `{"status":"ok"}`. Then open **http://localhost:5173** in Chrome.
4. Browser window about **1440×900** at 100% zoom. Close other tabs and silence notifications.
5. Do one practice run together, then reload the page so the recording starts on **Select a historical session**.

**If something breaks while recording:** click **Change Session** → **Load demo: Morgan vs Costa** and carry on from where you were.

---

## 2. Script

*Italics* are what to say. **Bold** is what to click. 🎤 shows who is talking.

### 0:00 — Introduction (≈40 s) · 🎤 A, then B

On screen: the **Select a historical session** page.

🎤 **A:** *"Hi, I'm [PERSON A]…"*
🎤 **B:** *"…and I'm [PERSON B]. We're the PitPulse AI team for CS 4800.02."*
🎤 **A:** *"PitPulse AI is a web app for historical Formula 1 race analysis. It puts telemetry comparison, tire and stint analysis and pit-strategy what-ifs in one workflow. It's React on the front end, FastAPI on the back end, and the historical data comes from the FastF1 library. I worked on the Data & Telemetry module…"*
🎤 **B:** *"…and I worked on Strategy & Platform: the strategy simulator, the API and integration. Note that this is historical analysis, not live timing, and every strategy result is labelled as an estimate."*

Point at the **Historical race analysis** badge.

### 0:40 — Session selection, FR-01 (≈30 s) · 🎤 A

Show the selectors: **Demo (offline)**, **PitPulse Demo Grand Prix**, **Race**, **Driver A = MOR (Alex Morgan)**, **Driver B = COS (Luca Costa)**.

🎤 **A:** *"You pick a season, an event, a session and up to two drivers. To keep the recording predictable we're using our seeded demo race. It's fictional and marked 'Demo data' on every screen. Real races come through FastF1 and our data adapter, and the result is cached so the next load is faster."*

Click **Load Analysis**.

### 1:10 — Overview dashboard, FR-03 / FR-04 / FR-08 (≈55 s) · 🎤 A

🎤 **A:** *"The Overview is the hub. The active session and both drivers stay in the header on every page."*

- KPI cards: *"MOR finished P5, COS P2. MOR set the faster best lap, 1:32.713, but finished 14 seconds behind. MOR stopped twice, on laps 17 and 39. COS stopped once."*
- **Lap-time trend**: the dashed lines mark the pit stops. Click **Gap**, then **Lap times** again.
- Insight under the chart: *"MOR was faster on 32 of the 45 comparable laps, so where did the 14 seconds go? That's the question for the rest of the demo."*
- **Data in this session**: *"These availability flags show which data exists for this session, so nothing is invented."*

Click **Compare Telemetry →**.

### 2:05 — Telemetry, FR-05 / FR-06 / FR-12 (≈60 s) · 🎤 A

🎤 **A:** *"The best laps are pre-selected: MOR lap 42 against COS lap 41, lined up on the same distance axis."*

1. Click **Speed → Throttle → Brake → RPM → Gear**, then **Speed** again.
2. **Running time delta**: *"When this line rises, MOR is losing time at that point of the lap."*
3. Mini-sector bars: click the **tallest red bar** (around mini-sector 3). It lights up on the speed trace.
4. *"MOR is 0.159 s faster over the lap. He loses most around 545 to 823 metres and gains it back at the end. The sector cards show the same thing."*
5. Optional: click **Swap** to show the controls change in place.

🎤 **A:** *"Demo telemetry is synthesised from a simple model of the fictional circuit, and the page says that."*

Click **View Tire Context →**.

### 3:05 — Tires & Stints, FR-07 (≈35 s) · 🎤 A → handoff

- Timeline: Soft 1–17, Medium 18–39, Hard 40–52.
- 🎤 **A:** *"Stint 1 on the Soft tire is marked **Degrading**: plus 0.12 seconds a lap, and almost a second lost late in the stint. It's the steepest red line on this chart. That's a fuel-corrected trend from lap times, not a tire-physics model."*
- Click **Stint 1 · Soft**, then **All stints**.

🎤 **A (handoff):** *"So the soft tire was fading. Would an earlier stop have helped? Over to [PERSON B] for the Strategy Lab."*

Click **Open Strategy Lab →**.

### 3:40 — Strategy Lab, FR-09 / FR-10 (≈70 s) · 🎤 B

🎤 **B:** *"Thanks. On the left is MOR's real strategy: stops on laps 17 and 39 and a race time of 1:21:50.5. Below it are the model inputs, fitted from this race's laps for each tire."*

1. **Strategy type → Undercut**. Pit Stop 1 jumps from lap 17 to **lap 14**.
2. **Run Simulation**. The result: **0.7 s faster (estimate)**, estimated race time **1:21:49.8**, tyre risk **Low**.

🎤 **B:** *"Both plans go through the same deterministic model, so identical inputs always give the same answer. We ran it ten times and got exactly the same result every time. Traffic, safety cars and weather aren't modelled, which is why we call it an estimate."*

3. Validation: drag **Pit Stop 2** to a lap before Pit Stop 1. The app shows **"Pit Stop 2 must occur after Pit Stop 1."** and won't run. Set it back to **lap 39**.
4. Optional: **Overcut** with Pit Stop 1 on **lap 20** gives **about 3.1 s slower**. Then go back to **Undercut** and **Run Simulation**.

Click **Compare Actual vs Alternative →**.

### 4:50 — Actual vs Alternative + Export, FR-11 / UC-11 (≈45 s) · 🎤 B

- 🎤 **B:** *"This screen puts the two plans side by side: stops 17 and 39 against 14 and 39."*
- **Where the time changes**: *"The alternative falls behind when it stops earlier, then wins the time back on fresher tires."*
- **Breakdown**: about −0.72 s from tires and pace, no change from the pit stops.
- **Evidence** cards: click **Tires & Stints →** to show the link back, then return using **Comparison / Insights** in the sidebar.
- Click **Export results**. 🎤 **B:** *"Export downloads the current analysis as JSON."*

### 5:35 — Error handling, FR-13 / NFR-09 (≈45 s) · 🎤 B

1. **Change Session** → **Session = Qualifying** → **Load Analysis**. 🎤 **B:** *"It tells you the demo only has the Race session and what to do next."*
2. **Session = Race**, **Event = Demo Grand Prix — Limited Data** → **Load Analysis** → **Telemetry**. *"Telemetry is missing for this session. The app says so, and the lap and sector comparison still works."*
3. **Tires & Stints**: *"Missing compounds show as Unknown. We never make up values."*

### 6:20 — Wrap-up (≈35 s) · 🎤 B, then A

🎤 **B:** *"On the engineering side: a layered React and FastAPI design, FastF1 isolated in one adapter, a cache for processed sessions, and 61 backend plus 14 frontend tests, all passing."*
🎤 **A:** *"Known limits: full telemetry for real races needs an F1 archive account, and the strategy model is deliberately simple. The documentation, test results and source code are all in our public GitHub repo."*
🎤 **B:** *"Thanks for watching. This was [PERSON B]…"*
🎤 **A:** *"…and [PERSON A]."*

Optional: show the GitHub tab, https://github.com/TylerBac0ng/PitPulse-AI

---

## 3. Optional: real historical race

Only include this if you've rehearsed it on recording day. Choose **Try real race: 2023 Bahrain** (VER vs ALO). The first load takes about 5–15 s. Without an F1 archive account the app clearly says that telemetry, sectors and compounds are unavailable, and the lap times, positions and pit stops shown are real. If the data service can't be reached, the app shows a readable error with **Use Demo season**. That's fine as an error-handling example, but don't present it as real data.

## 4. Submission checklist

- [ ] Both names said at the start and the end of the video.
- [ ] Video uploaded (Canvas, or YouTube/Drive set to unlisted or "anyone with the link"), and the link tested in a private window.
- [ ] Repo link in the submission: https://github.com/TylerBac0ng/PitPulse-AI (public).
- [ ] Role-to-person table filled in, in `docs/Project_Charter.md` §4.
- [ ] Submitted by **end of day Friday, December 11**.
