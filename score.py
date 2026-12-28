"""Replay paired outcomes without any model."""
from pathlib import Path
import json, math
from benchmark import tasks, prompts
from diagnose import threshold

def score(path):
    rows=[json.loads(line) for line in Path(path).read_text().splitlines()]
    cases=list(tasks())
    assert len(rows)==len(cases)*3
    decisions=[]
    for i,t in enumerate(cases):
        group=sorted((r for r in rows if r["i"]==i),key=lambda r:r["arm"])
        assert [r["arm"] for r in group]==[0,1,2] and len(set(r["tokens"] for r in group))==1
        diag=threshold(t["claim"],0,16)
        qs=prompts(t,diag["largest_bad"][0])
        for r in group:
            assert all(r[k]==v for k,v in t.items()) and json.loads(json.dumps(diag))==r["tool"]
            assert r["prompt"].lstrip(" .\n")==qs[r["arm"]]
            assert len(r["prob"])==4 and all(0<=v<=1 for v in r["prob"]) and abs(sum(r["prob"])-1)<1e-4
        answers=[r["prob"].index(max(r["prob"])) for r in group]
        answers.append(t["options"].index(diag["minimum_nonempty_cutoff"]))
        decisions.append((t["family"],[answer==t["key"] for answer in answers]))
    def summarize(data):
        a,b,c,d=map(sum,zip(*data))
        gains=sum(not x and z for x,_,z,_ in data)
        lost=sum(x and not z for x,_,z,_ in data)
        n=gains+lost
        p=min(1,2*sum(math.comb(n,k) for k in range(min(gains,lost)+1))/2**n)
        return dict(n=len(data),neutral=a,advice=b,evidence=c,checker=d,
                    gained=gains,lost=lost,preserved=a-lost,both_wrong=len(data)-a-gains,
                    descriptive_paired_sign_p=p)
    return dict(input_per_arm=sum(r["tokens"] for r in rows if r["arm"]==0),
                total=summarize([x for _,x in decisions]),
                families={f:summarize([x for name,x in decisions if name==f]) for f in sorted(set(n for n,_ in decisions))})

if __name__=="__main__":
    print(json.dumps(score(Path(__file__).with_name("pilot.jsonl")),indent=2))
