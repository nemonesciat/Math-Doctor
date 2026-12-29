"""Offline scoring. No reference function imported by the selector."""
import json
from pathlib import Path
from collections import Counter
from orbit_trial import ARMS, views
from orbit_rules import policies, LAWS, compile_law

ROOT=Path(__file__).parent
def reference(k,m):
    a,b,c,d=m
    return (a*d-b*c,a*d+b*c,sum(m),sum(x*x for x in m))[k]%7

def score():
    data=json.loads((ROOT/"orbit_items.json").read_text())
    assert len(data)==28
    result={}
    answers={}
    for arm in ARMS:
        rows=[json.loads(line) for line in (ROOT/f"orbit_{arm}.jsonl").read_text().splitlines()]
        logs=[tuple(r[key] for key in ("arm","i","v","y","tokens","repeat")) for r in rows]
        primary={(i,v):y for tag,i,v,y,t,r in logs if not r}
        assert len(logs)==88 and len(primary)==84 and all(tag==arm for tag,*_ in logs)
        assert [(i,v) for i,v in sorted((i,v) for _,i,v,_,_,r in logs if r)]==[(i,i%3) for i in range(4)]
        result[arm]=[sum(t for _,_,_,_,t,_ in logs),sum(y!=primary[i,v] for _,i,v,y,_,r in logs if r)]
        answers[arm]=primary
    print("Input tokens, repeat flips",result)
    assert len({x[0] for x in result.values()})==1
    records=[]
    errors=Counter()
    risk=Counter()
    for i,(k,m) in enumerate(data):
        rows=[[answers[arm][i,v] for v in range(3)] for arm in ARMS]
        p=policies(k,rows)
        y=reference(k,m)
        p.update(zero=0,exact=y)
        records.append((k,y,p))
        corrected=[x*c%7 for x,c in zip(rows[0],compile_law(*LAWS[k]))]
        errors[sum(x!=y for x in corrected)]+=1
        a,b,c=corrected
        if b==c!=a:
            risk[("accepted" if p["gated"]==b else "blocked",
                  "repair" if b==y else "loss" if a==y else "wrong to wrong")]+=1
        if a!=y:
            risk["intervened original correct"]+=int(any(row[0]==y for row in rows[1:]))
        risk["swapped digit"]+=int(rows[0][1]!=rows[0][0])
        risk["doubled digit"]+=int(rows[0][2]!=rows[0][0])
        if len(set(corrected))==1 and corrected[0]!=y:print("unanimous error",i)
    print("Errors in untreated triples",sorted(errors.items()))
    print("Diagnostics",dict(risk))
    for name in records[0][2]:
        hits=[sum(k==family and p[name]==y for k,y,p in records) for family in range(4)]
        gains=[i for i,(_,y,p) in enumerate(records) if p[name]==y!=p['base']]
        losses=[i for i,(_,y,p) in enumerate(records) if p[name]!=y==p['base']]
        print(name,sum(hits),hits,"gain",gains,"loss",losses,"hist",[sum(p[name]==j for _,_,p in records) for j in range(7)])
    return records

if __name__=="__main__":
    score()
