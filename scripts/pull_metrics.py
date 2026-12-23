"""Pull executions for the agent into tests/metrics.csv (cost and duration) and keep raw latency data.

Per-turn latency is shown in Call History.
"""
import csv, json, sys
from common import ROOT, bolna, load_env

agent_id = load_env().get("BOLNA_AGENT_ID") or sys.exit("BOLNA_AGENT_ID is empty in .env")
status, body, _ = bolna("GET", f"/agent/{agent_id}/executions")
if status != 200:
    sys.exit(f"{status} {body}")
rows = body if isinstance(body, list) else body.get("data", [])

done = [r for r in rows if r.get("status") == "completed"]
with open(ROOT / "tests" / "metrics.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["execution_id", "duration_s", "cost_cents", "time_to_first_audio_ms"])
    for r in done:
        lat = r.get("latency_data") or {}
        w.writerow([r.get("id"), r.get("conversation_duration"), r.get("total_cost"), lat.get("time_to_first_audio")])
(ROOT / "tests" / "latency_raw.json").write_text(
    json.dumps({r["id"]: r.get("latency_data") for r in done}, indent=2), encoding="utf-8")
print(f"{len(done)} completed of {len(rows)} executions. Written: tests/metrics.csv, tests/latency_raw.json")
if len(done) < len(rows):
    print("Calls not yet 'completed' have no cost. Run again in a minute.")
