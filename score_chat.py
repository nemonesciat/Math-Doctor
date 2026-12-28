"""Score the first labelled integer only. No inference, no eval, no network."""
import json, re, math
from collections import Counter
from pathlib import Path
from conversation import questions, CAPS, Client, execute

# Signed ad-bc, |ad-bc|/gcd(a,b,c,d) for nonsingular 2x2, and one
# above the last failure (3,13,17,10). These labels never enter a prompt.
KEYS = [11,60,4,43,1,14,0,225,18,25,117,11]
FAMILIES = ("det","smith","threshold")

def answer(turn,strict=False):
    m = re.match(r"^\s*ANSWER:\s*([-+]?\d+)(?![\d./])",turn["text"],re.I)
    if not m and not strict:
        m=re.match(r"^\s*\**ANSWER\s*:\**\s*\**([-+]?\d+)(?![\d/]|\.\d)",turn["text"],re.I)
    return int(m[1]) if m else None

def canonical(q):
    if "[[" in q:
        return "math_rank", {"matrix":json.loads(q[q.index("[["):q.index("]]")+2])}
    return "math_threshold",dict(claim=q.split("such that ")[1].split(" for every")[0],lower=0,upper=23)

def extract(family, result):
    data=json.loads(result)
    if family=="smith":
        return int(data["smith_nonzero_Z"][-1])
    if family=="det":
        return int(data["determinant"])
    return data["minimum_nonempty_cutoff"]

def transitions(a,b):
    return dict(gains=sum(not x and y for x,y in zip(a,b)),
        losses=sum(x and not y for x,y in zip(a,b)),
        retained=sum(x and y for x,y in zip(a,b)),
        neither=sum(not x and not y for x,y in zip(a,b)))

def score(path, verify=False, strict=False):
    rows=[json.loads(s) for s in Path(path).read_text(encoding="utf8").splitlines()]
    assert [r["i"] for r in rows]==list(range(len(KEYS)))
    assert [r["question"] for r in rows]==list(questions())
    marks={k:[] for k in ("draft","manual","doctor")}
    tools=Counter()
    budgets={k:Counter() for k in ("manual","doctor")}
    cases=[]
    for row,key in zip(rows,KEYS):
        idx=row["i"]
        family=FAMILIES[idx%3]
        draft=row["draft"]
        marks["draft"].append(answer(draft,strict)==key)
        rec=[idx,family,key,answer(draft,strict)]
        for arm in budgets:
            branch=row["arms"][arm]
            turns=[draft,branch["audit"],branch["final"]]
            for t,limit in zip(turns,CAPS):
                assert 0<=t["completion"]<=limit and t["prompt"]+limit<=1536
                budgets[arm].update(prompt=t["prompt"],generated=t["completion"])
            v=answer(turns[-1],strict)
            marks[arm].append(v==key)
            rec.append(v)
        tool=row["arms"]["doctor"]["tool"]
        tools[tool["status"]]+=1
        rec.append(tool["status"])
        if tool["status"]=="ok":
            same=(tool["name"],tool["args"])==canonical(row["question"])
            tools["same_inputs"]+=int(same)
            if same:
                assert extract(family,tool["result"])==key
                tools["matched_output"]+=int(rec[5]==key)
        cases.append(rec)
    out=dict(correct={k:sum(v) for k,v in marks.items()},
        families={f:{k:sum(v[i::3]) for k,v in marks.items()} for i,f in enumerate(FAMILIES)},
        draft_to_manual=transitions(marks["draft"],marks["manual"]),
        draft_to_doctor=transitions(marks["draft"],marks["doctor"]),
        manual_to_doctor=transitions(marks["manual"],marks["doctor"]),
        tools=tools, budgets=budgets, cases=cases)
    if verify:
        with Client() as client:
            for row,key in zip(rows,KEYS):
                name,args=canonical(row["question"])
                r=execute(client,"CALL "+name+" "+json.dumps(args))
                assert r["status"]=="ok" and extract(FAMILIES[row["i"]%3],r["result"])==key
                tool=row["arms"]["doctor"]["tool"]
                replay=execute(client,row["arms"]["doctor"]["audit"]["text"])
                for k in ("status","name","args","result"):
                    assert replay.get(k)==tool.get(k)
        out["oracle_encoded_tool_baseline"]=len(rows)
    return out

if __name__=="__main__":
    import sys
    print(json.dumps(score(Path(__file__).with_name("chat.jsonl"),"--verify" in sys.argv,"--strict" in sys.argv)))
