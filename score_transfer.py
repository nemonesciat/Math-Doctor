"""The model selects a type of calculation. Only the host supplies inputs."""
from pathlib import Path
import json, sys, itertools
from conversation import Client, execute
from transfer import tasks, menu, ARMS
from score_selective import integer, read, independent
ROOT=Path(__file__).resolve().parent
OPS=("det","smith","null","sum")

def evaluate(op,m,data):
    if op=="det":return int(data["determinant"]) if "determinant" in data else None
    null=len(m[0])-data["rank_Q"]
    if op=="null":return null
    factors=data["smith_nonzero_Z"]
    if not factors:return None
    s=int(factors[-1])
    if op=="smith":return s
    assert op=="sum"
    return s+null+1

def reference(k,m):
    def key(kind,mat):return independent(kind,{"matrix":mat})
    if k=="sum":return key("smith",m)+key("nullity",[row+[0] for row in m])
    return key("nullity" if k=="null" else k,m)

def collect():
    with Client() as c:
        for _,m,_ in tasks():
            r=execute(c,"CALL math_rank "+json.dumps(dict(matrix=m)))
            assert r["status"]=="ok"
            yield r

def score(rows,calls):
    x={a:[] for a in (*ARMS,"protected","control")}
    costs={a:[0,0] for a in ARMS}
    gold=[]; picked=[]; selected=[]; tool_time=0
    for i,((k,m,q),row,call) in enumerate(zip(tasks(),sorted(rows,key=lambda r:r["i"]),calls,strict=True)):
        assert row["i"]==i and row["q"]==q
        assert call["args"]==dict(matrix=m) and call["name"]=="math_rank" and call["status"]=="ok"
        data=json.loads(call["result"])
        tool_time+=call["seconds"]
        for a in ARMS:
            r=row["arms"][a]
            assert 0<=r["completion"]<=8 and r["prompt"]+8<=1536
            costs[a][0]+=r["prompt"]
            costs[a][1]+=r["completion"]
            if a!="program":x[a].append(integer(r["text"]))
        letter=row["arms"]["program"]["text"].strip()
        op=OPS[menu(i)["ABCD".index(letter)]] if letter in list("ABCD") else None
        selected.append(op)
        picked.append(op==k)
        y=evaluate(op,m,data) if op else None
        x["program"].append(y)
        trusted=evaluate(k,m,data)
        x["protected"].append(y if op==k and y==trusted else x["plain"][-1])
        x["control"].append(trusted)
        gold.append(reference(k,m))
    assert gold==x["control"] and len(gold)==24
    def metrics(z):
        good=[a==b for a,b in zip(z,gold)]
        return dict(score=sum(good),families=[sum(good[j::4]) for j in range(4)],
            gains=sum(a!=b and c for a,b,c in zip(x["plain"],gold,good)),
            losses=sum(a==b and not c for a,b,c in zip(x["plain"],gold,good)))
    recoverable={i for i,b in enumerate(picked) if b and x["plain"][i]!=gold[i]}
    portfolio=next(s for n in range(5) for s in itertools.combinations(OPS,n)
                   if all(selected[i] in s for i in recoverable))
    return dict(metrics={a:metrics(v) for a,v in x.items()},correct_selection=sum(picked),
        selection_by_family=[sum(picked[j::4]) for j in range(4)],
        program_letters=[sum(row["arms"]["program"]["text"].strip()==c for row in rows) for c in "ABCD"],
        portfolio=portfolio,tokens=costs,tool_seconds=tool_time)

if __name__=="__main__":
    path=ROOT/"transfer-checks.jsonl"
    if "--collect" in sys.argv:
        with path.open("x",encoding="utf8") as f:
            for result in collect():f.write(json.dumps(result)+"\n")
    else:
        calls=read(path)
        if "--verify" in sys.argv:
            for a,b in zip(calls,collect(),strict=True):
                assert all(a[k]==b[k] for k in ("name","args","status","result"))
        rows=read(ROOT/"transfer.jsonl")
        if "--menu-only" in sys.argv or "--length-control" in sys.argv:
            matched="--length-control" in sys.argv
            baseline={r["i"]:r for r in read(ROOT/("length.jsonl" if matched else "menu.jsonl"))}
            assert len(baseline)==24
            for r in rows:
                other=baseline[r["i"]]
                assert r["q"]==other["q"]
                if matched:assert r["arms"]["program"]["prompt"]==other["arms"]["program"]["prompt"]
                r["arms"]["program"]=other["arms"]["program"]
        print(json.dumps(score(rows,calls),indent=2))
