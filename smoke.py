"""Run the public-file subset from a clean temporary directory."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    for f in ("server.py", "tools.json", "audit.py", "exact.py", "diagnose.py", "reason.py", "verify.py", "review.py"):
        shutil.copy(Path(__file__).with_name(f), tmp)
    requests = []
    def send(method, **params):
        requests.append(dict(jsonrpc="2.0", method=method, id=len(requests), params=params))
    def call(name, **args):
        prefix="math_"
        send("tools/call", name=prefix+name, arguments=args)
    send("initialize", protocolVersion="2025-06-18")
    send("tools/list")
    for a,b in [(1,4),(2,2)]:
        call("rank", matrix=[[a,0],[0,b]])
    call("symbolic", action="equal", expression="(x**2-1)/(x-1)", rhs="x+1")
    call("counterexample", claim="x**2 > 0", domains={"x":[-2,2]})
    call("audit", claim="Equal determinants imply equal Smith factors",
         relation="implication", probe="determinant_smith")
    call("rank", matrix=[[1,2],[3]])
    call("read", id="STATUS")
    call("counterexample", claim="x**2 >= 0", domains={"x":[-2,2]})
    call("threshold",claim="2*x+1>6",lower=-5,upper=9)
    call("guards",claim="x*x>0",domains={"x":[-2,2]},candidates=["x!=0","x>0","x>10"])
    steps=[dict(id="a",status="refuted",routes=[]),dict(id="b",status="open",routes=[]),
           dict(id="c",status="derived",routes=[["a"],["b"]])]
    call("trace",steps=steps,goal="c")
    call("trace",steps=[dict(id="a",status="derived",routes=[["a"]])],goal="a")
    call("threshold",claim="x/x==1",lower=-1,upper=1)
    call("lean",claim="2*x+1>6",cutoff=3)
    call("lean",claim="x>0",cutoff=0,upper=3)
    call("lean",claim="x==x; sorry",cutoff=1)
    orig={"matrix":[[3,8],[2,5]]}
    call("review",quantity="det",original=orig,draft=1,proposal=-1,tool="math_rank",arguments=orig)
    inp = "".join(json.dumps(q)+"\n" for q in requests)
    proc = subprocess.run([sys.executable,"-I","server.py"],cwd=tmp,input=inp,
                          text=True,capture_output=True,check=True,timeout=60)
    out = [json.loads(line) for line in proc.stdout.splitlines()]
    assert [o["id"] for o in out]==list(range(len(requests)))
    assert len(out[1]["result"]["tools"])==9
    def value(i):
        r=out[i]["result"]
        assert not r["isError"],r
        return json.loads(r["content"][0]["text"])
    assert value(2)["smith_nonzero_Z"]==["1","4"]
    assert value(3)["smith_nonzero_Z"]==["2","2"]
    assert value(4)["identical"] and value(4)["require"]
    assert value(5)["witness"]=={"x":0}
    probe = value(6)["search"]["determinant_smith"]
    assert probe["status"]=="counterexample" and probe["determinant"]=="4"
    assert out[7]["result"]["isError"] and out[8]["result"]["isError"]
    assert value(9)["tested"]==5 and "no witness" in value(9)["status"]
    assert value(10)["minimum_nonempty_cutoff"]==3
    assert {tuple(s["requires"]) for s in value(11)["minimal_sets"]}=={("x!=0",),("x>0",)}
    assert value(12)["status"]=="open" and out[13]["result"]["isError"]
    assert value(14)["undefined"]==1
    if shutil.which("lean"):
        assert value(15)["checked"] and not value(16)["checked"]
    else:
        assert out[15]["result"]["isError"]
    assert out[17]["result"]["isError"]
    assert value(18)["verified"]
    print("Math Doctor passed offline checks. Lean on PATH:", bool(shutil.which("lean")))
