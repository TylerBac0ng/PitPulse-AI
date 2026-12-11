"""API-level verification: N05 determinism, E01-E10 error cases, real-source reachability."""
import hashlib, json, sys, time
import urllib.request, urllib.error

API = "http://127.0.0.1:8010/api"

def call(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, method=method,
                                 headers={"content-type": "application/json"})
    t = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, json.loads(r.read()), time.perf_counter() - t
    except urllib.error.HTTPError as e:
        raw = e.read()
        try:
            return e.code, json.loads(raw), time.perf_counter() - t
        except ValueError:
            return e.code, raw.decode(errors="replace"), time.perf_counter() - t

out = {}
s, d, _ = call("POST", "/analysis/load", {"season": "demo", "round": 1, "driver_a": "MOR", "driver_b": "COS"})
key = d["session"]["key"]
out["demo_key"] = key

# N05: 10 identical runs
scen = {"driver": "MOR", "pit_laps": [14, 39], "compounds": ["SOFT", "MEDIUM", "HARD"], "strategy_type": "undercut"}
hashes, deltas = [], []
for _ in range(10):
    s, r, _ = call("POST", f"/analysis/{key}/strategy/simulate", scen)
    res = r.get("result", r)
    hashes.append(hashlib.sha256(json.dumps(res, sort_keys=True).encode()).hexdigest()[:12])
    deltas.append(res.get("delta_s", res.get("estimated_delta_s")))
out["N05"] = {"status": s, "hashes": hashes, "identical": len(set(hashes)) == 1, "deltas": deltas,
              "result_keys": list(res.keys()) if isinstance(res, dict) else None}

# F09 baseline actual plan => zero delta
s, r, _ = call("POST", f"/analysis/{key}/strategy/simulate",
               {"driver": "MOR", "pit_laps": [17, 39], "compounds": ["SOFT", "MEDIUM", "HARD"], "strategy_type": "baseline"})
out["F09_actual_plan"] = {"status": s, "body": r.get("result", r) if isinstance(r, dict) else r}

# Error cases
lim = call("POST", "/analysis/load", {"season": "demo", "round": 2, "driver_a": "MOR", "driver_b": "COS"})
lim_key = lim[1]["session"]["key"] if lim[0] == 200 else None
cases = {
    "E01 round 0": ("POST", "/analysis/load", {"season": "demo", "round": 0, "driver_a": "MOR"}),
    "E02 missing driver A": ("POST", "/analysis/load", {"season": "demo", "round": 1}),
    "E03 unknown driver XYZ": ("POST", "/analysis/load", {"season": "demo", "round": 1, "driver_a": "XYZ"}),
    "E04 duplicate drivers": ("POST", "/analysis/load", {"season": "demo", "round": 1, "driver_a": "MOR", "driver_b": "MOR"}),
    "E05 demo qualifying": ("POST", "/analysis/load", {"season": "demo", "round": 1, "session": "Q", "driver_a": "MOR"}),
    "E06 limited-data telemetry": ("POST", f"/analysis/{lim_key}/telemetry", {"driver_a": "MOR", "lap_a": 10, "driver_b": "COS", "lap_b": 10}),
    "E07 invalid lap": ("POST", f"/analysis/{key}/telemetry", {"driver_a": "DUA", "lap_a": 50, "driver_b": "COS", "lap_b": 10}),
    "E08 pits reversed": ("POST", f"/analysis/{key}/strategy/simulate", {"driver": "MOR", "pit_laps": [30, 20], "strategy_type": "baseline"}),
    "E09 pits too close": ("POST", f"/analysis/{key}/strategy/simulate", {"driver": "MOR", "pit_laps": [20, 21], "strategy_type": "baseline"}),
    "E10 unloaded session": ("GET", "/analysis/1999-1-R/overview?driver_a=MOR", None),
}
errs = {}
for name, (m, p, b) in cases.items():
    s, r, _ = call(m, p, b)
    msg = None
    if isinstance(r, dict):
        e = r.get("error") if isinstance(r.get("error"), dict) else {}; msg = e.get("message") or r.get("message") or r.get("detail") or (r.get("availability") and "partial") or None
        if name.startswith("E06"):
            msg = json.dumps({k: r[k] for k in r if k in ("availability", "message", "telemetry_available", "notice")})[:300] or str(list(r.keys()))
    errs[name] = {"status": s, "message": (json.dumps(msg) if not isinstance(msg, str) else msg)[:300],
                  "keys": list(r.keys())[:8] if isinstance(r, dict) else None}
out["errors"] = errs

# Real-source reachability (single attempt)
s, r, dt = call("POST", "/analysis/load", {"season": "2023", "round": 1, "driver_a": "VER", "driver_b": "ALO"})
out["real_2023_bahrain"] = {"status": s, "seconds": round(dt, 2),
                            "source": r.get("session", {}).get("source") if isinstance(r, dict) else None,
                            "fallback": r.get("fallback") if isinstance(r, dict) else None}
print(json.dumps(out, indent=2, default=str))
