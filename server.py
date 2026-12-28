"""Local stdio preview. All arithmetic runs in a separate, timed worker."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TOOLS = json.loads((ROOT / "tools.json").read_text(encoding="utf8"))
SCHEMAS = {t["name"]: t["inputSchema"] for t in TOOLS}
VERSIONS = ("2024-11-05", "2025-03-26", "2025-06-18", "2025-11-25")


def call(name, args):
    schema = SCHEMAS.get(name)
    if not schema or not isinstance(args, dict):
        raise ValueError("Expected a known tool and an argument object")
    if set(args) - set(schema["properties"]) or set(schema["required"]) - set(args):
        raise ValueError("Unexpected or missing arguments")
    payload = json.dumps([name, args], allow_nan=False).encode()
    if len(payload) > 16000:
        raise ValueError("Reduce input size")
    proc = subprocess.run([sys.executable, "-I", str(ROOT / ("review.py" if name=="math_review" else "exact.py"))],
                          input=payload, capture_output=True, timeout=20 if name=="math_lean" else 10,
                          creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    if not proc.stdout:
        raise ValueError("Worker unavailable. Check Python and SymPy.")
    value = json.loads(proc.stdout)
    if proc.returncode:
        raise ValueError(str(value)[:300])
    return json.dumps(value)


def rpc(q):
    if not isinstance(q, dict) or q.get("jsonrpc") != "2.0" or not isinstance(q.get("method"), str):
        raise ValueError("Invalid request")
    if "id" not in q:
        return None
    r = {"jsonrpc": "2.0", "id": q["id"]}
    m, p = q["method"], q.get("params", {})
    if not isinstance(p, dict):
        r["error"] = {"code": -32602, "message": "Invalid parameters"}
    elif m == "initialize":
        v = p.get("protocolVersion")
        r["result"] = dict(protocolVersion=v if v in VERSIONS else VERSIONS[-1],
                           serverInfo=dict(name="math-doctor", version="0.1.0a2"),
                           capabilities=dict(tools=dict(listChanged=False)))
    elif m == "ping":
        r["result"] = {}
    elif m == "tools/list":
        r["result"] = {"tools": TOOLS}
    elif m == "tools/call":
        try:
            reply, err = call(p.get("name"), p.get("arguments", {})), False
        except subprocess.TimeoutExpired:
            reply, err = "Time limit. No conclusion.", True
        except (ValueError, TypeError, OSError) as exc:
            reply, err = str(exc)[:300], True
        r["result"] = dict(content=[dict(type="text", text=reply)], isError=err)
    else:
        r["error"] = dict(code=-32601, message="Unknown method")
    return r


def main():
    stream=sys.stdin.buffer
    while True:
        line=stream.readline(65537)
        if not line:
            break
        if len(line)>65536:
            while line and not line.endswith(b"\n"):
                line=stream.readline(65537)
            print(json.dumps({"jsonrpc":"2.0","id":None,
                "error":{"code":-32600,"message":"Request exceeds 64 KiB"}}),flush=True)
            continue
        try:
            result = rpc(json.loads(line))
        except (ValueError, RecursionError):
            result = {"jsonrpc": "2.0", "id": None,
                      "error": {"code": -32600, "message": "Invalid request"}}
        if result is not None:
            print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
