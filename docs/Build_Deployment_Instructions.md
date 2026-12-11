# PitPulse AI — Build & Deployment Instructions

DEV deliverable | v0.2.0 | As-built local deployment, based on repository README, configuration and package scripts.

## 1. Prerequisites

- Python 3.11+ (README reports development with 3.12), Node.js 18+ (README reports 22.11 LTS), npm and Git.
- Internet for installing dependencies and accessing real historical data; after installation the seeded demo can run offline.
- No PostgreSQL server or account registration is needed for the MVP.

## 2. Get source and install

```bash
git clone https://github.com/TylerBac0ng/PitPulse-AI.git
cd PitPulse-AI
cd backend
python -m venv .venv
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate
```

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# backend directory
python -m pip install -r requirements-dev.txt
cd ../frontend
npm ci
```

If an exact dependency pin cannot be resolved, record the install error and fix dependency compatibility in the repository; do not silently change the release's dependency versions and claim the baseline built.

## 3. Run locally

Terminal A (backend, virtual environment activated):

```bash
cd backend
python -m uvicorn app.main:app --port 8010
```

For explicit offline mode, set the environment variable before starting: `export PITPULSE_OFFLINE=1` (macOS/Linux), or `$env:PITPULSE_OFFLINE='1'` (PowerShell). To re-enable real data, remove the variable or set it to `0` and restart. See `backend/.env.example` for configuration names. Do not commit real F1 credentials; the full archive path depends on permitted source access. Set runtime environment variables explicitly; copying an example file alone does not guarantee that Python loads it.

Terminal B (frontend):

```bash
cd frontend
npm run dev
```

Open `http://localhost:5173`. API health check: `http://127.0.0.1:8010/api/health`. Interactive API docs: `http://127.0.0.1:8010/docs`. Vite proxies `/api` to the backend. If the backend port changes, set `VITE_API_TARGET` to the new target before starting Vite.

## 4. Build and release

```bash
# frontend directory
npm run build
```

Output is `frontend/dist/`. For an optional local production-build preview with the backend still running, use `npm run preview` (verify API routing on the chosen preview port; use the development server for the documented demo if routing is not configured). No production hosting is required for the current release. If hosting the built frontend, configure a static web server to serve `dist/` with SPA fallback and proxy `/api` to a reachable FastAPI/Uvicorn instance, or configure the appropriate frontend API routing and backend CORS. Use HTTPS, allowed origins and server-side secrets in a public deployment. No hosted service has been verified in this review.

## 5. Smoke test and QA

1. Health endpoint responds with `{"status":"ok"}`.
2. Load Demo → PitPulse Demo Grand Prix → Race → MOR vs COS.
3. View overview, compare telemetry, inspect tires, run an earlier/later pit scenario, open comparison, download JSON.
4. Load limited-data demo; check readable messages and remaining usable information.
5. Run automated suites using `python docs/qa/run_checks.py` from repo root or commands in README. Complete the manual test plan and attach evidence.

## 6. Troubleshooting and delivery

| Symptom | Check |
|---|---|
| Frontend cannot load data | API running on expected port, proxy target and CORS configuration |
| Real data unavailable | Internet/source access, environment settings; select labeled Demo for offline presentation |
| Port already occupied | Choose an available backend port and update proxy target |
| Cache unreadable | Use a separate cache directory for QA; preserve existing data and restart |
| Build or dependency error | Confirm versions and exact error; log a defect before changing release dependencies |

Source distribution: include frontend/backend source, dependency manifests and lockfiles, seeded JSON, `.env.example`, docs and README. Exclude `.venv`, `node_modules`, generated `dist`, caches and credentials. Screenshots may be added from the running app; do not use mock images as evidence of execution. Record the actual release commit and test status with the release notes.
