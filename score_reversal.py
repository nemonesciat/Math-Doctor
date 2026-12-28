"""Report both-label accuracy. The unit is one question, not a call."""
import json
from pathlib import Path
from reversal import cases, queries
from diagnose import threshold

def score(path):
    rows=[json.loads(s) for s in Path(path).read_text().splitlines()]
    ts=list(cases())
    assert len(rows)==4*len(ts)
    outcomes=[]
    for i,t in enumerate(ts):
        keys={(rev,arm):q for rev,arm,q in queries(t)}
        group=[r for r in rows if r["i"]==i]
        assert len(group)==4 and len({r["tokens"] for r in group})==1
        valid=threshold(t["claim"],t["cutoff"],16)
        assert (valid["failed"]==0)==bool(t["truth"])
        successes=[0,0]
        for r in group:
            a,b=r["arm"],r["reverse"]
            assert r["prompt"].lstrip(" .\n")==keys.pop((b,a))
            assert all(r[k]==v for k,v in t.items())
            p=r["prob"]
            assert len(p)==2 and abs(sum(p)-1)<1e-4 and min(p)>=0
            successes[a]+=int((int(p[1]>p[0]) ^ b)==t["truth"])
        outcomes.append(successes)
    stats=[dict(correct_calls=sum(c),both_correct=c.count(2),both_wrong=c.count(0),
        label_sensitive=c.count(1)) for c in zip(*outcomes)]
    return dict(input_per_arm=sum(r["tokens"] for r in rows if r["arm"]==0),
        neutral=stats[0],evidence=stats[1],gains=sum(a<2 and b==2 for a,b in outcomes),
        losses=sum(a==2 and b<2 for a,b in outcomes),checker=len(ts))

if __name__=="__main__":
    print(json.dumps(score(Path(__file__).with_name("reversed.jsonl")),indent=2))
