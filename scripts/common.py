"""Shared helpers: .env, {{PLACEHOLDER}} rendering, HTTP. Standard library only."""
import json, os, re, sys, time, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOLNA = "https://api.bolna.ai"
for stream in (sys.stdout, sys.stderr):
    stream.reconfigure(encoding="utf-8")


def load_env():
    env, path = {}, ROOT / ".env"
    if path.exists():
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                env[k.strip()] = v.strip().strip('"')
    return env


def set_env(key, value):
    path = ROOT / ".env"
    lines = path.read_text(encoding="utf-8-sig").splitlines() if path.exists() else []
    lines = [l for l in lines if not l.startswith(key + "=")] + [f"{key}={value}"]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def values():
    """Non-empty .env values used to fill {{NAME}} placeholders."""
    return {k: x for k, x in load_env().items() if x}


def render(obj, v, missing):
    """Replace {{NAME}} in every string. Unfilled values are recorded in `missing`."""
    if isinstance(obj, dict):
        return {k: render(x, v, missing) for k, x in obj.items()}
    if isinstance(obj, list):
        return [render(x, v, missing) for x in obj]
    if not isinstance(obj, str):
        return obj

    def sub(m):
        val = str(v.get(m.group(1), ""))
        if not val:
            missing.add(m.group(1))
            return m.group(0)
        return val

    return re.sub(r"\{\{([A-Z_0-9]+)\}\}", sub, obj)


def http(method, url, body=None, headers=None, timeout=30):
    """Returns (status, parsed JSON or text, milliseconds). Status 0 means no response."""
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("User-Agent", "voice-agent-scripts/1.0")
    req.add_header("Content-Type", "application/json")
    for k, val in (headers or {}).items():
        req.add_header(k, val)
    start = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            status, raw = r.status, r.read()
    except urllib.error.HTTPError as e:
        status, raw = e.code, e.read()
    except OSError as e:
        status, raw = 0, str(e).encode()
    ms = int((time.time() - start) * 1000)
    text = raw.decode("utf-8", "replace")
    try:
        return status, json.loads(text), ms
    except ValueError:
        return status, text, ms


def bolna(method, path, body=None):
    key = load_env().get("BOLNA_API_KEY")
    if not key:
        sys.exit("BOLNA_API_KEY is empty in .env")
    return http(method, BOLNA + path, body, {"Authorization": f"Bearer {key}"})
