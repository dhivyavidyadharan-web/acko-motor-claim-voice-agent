"""Create or update the Bolna agent from prompts/, config/ and tools/.

  python scripts/deploy_agent.py --dry-run   show the payload, send nothing
  python scripts/deploy_agent.py             create, or update if BOLNA_AGENT_ID is set
"""
import argparse, json, sys
from common import ROOT, bolna, load_env, render, set_env, values

ap = argparse.ArgumentParser()
ap.add_argument("--dry-run", action="store_true")
args = ap.parse_args()

load = lambda name: json.loads((ROOT / name).read_text(encoding="utf-8"))
# transfer_call is not deployed: the handover is spoken and the call ends (tools/transfer_call.md)
TOOLS = ["verify_policy", "get_claim_status", "file_claim"]
v, missing = values(), set()
v["SYSTEM_PROMPT"] = (ROOT / "prompts" / "agent_prompt.md").read_text(encoding="utf-8")

payload = render(load("config/agent_config.json"), v, missing)
tools_config = payload["agent_config"]["tasks"][0]["tools_config"]
tools_config["multilingual_config"] = render(load("config/multilingual.json"), v, missing)

tools, params = [], {}
for name in TOOLS:
    tool = render(load(f"tools/{name}.json"), v, missing)
    params[tool["name"]] = tool.pop("value")
    tools.append(tool)
tools_config["api_tools"] = {"tools": tools, "tools_params": params}

if args.dry_run:
    shown = json.dumps(payload, ensure_ascii=False, indent=2)
    for key in ("SANDBOX_API_TOKEN", "BOLNA_API_KEY", "TRANSFER_PHONE_NUMBER"):
        if load_env().get(key):
            shown = shown.replace(load_env()[key], "***")
    print(shown)
    print("\nUNFILLED:", ", ".join(sorted(missing)) or "none")
    sys.exit(0)

if missing:
    sys.exit("Not sent. Fill these in .env: " + ", ".join(sorted(missing)))

agent_id = load_env().get("BOLNA_AGENT_ID")
status, body, ms = bolna("PUT" if agent_id else "POST", f"/v2/agent/{agent_id}" if agent_id else "/v2/agent", payload)
print(status, json.dumps(body, ensure_ascii=False), f"{ms} ms")
if status not in (200, 201):
    sys.exit(1)
if not agent_id:
    set_env("BOLNA_AGENT_ID", body["agent_id"])
    print("Saved BOLNA_AGENT_ID to .env")
