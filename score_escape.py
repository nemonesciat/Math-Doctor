"""No fitting. Counterfactual selectors replay the same three maps."""
import json
from collections import Counter
from escape import order,ALPH
from escape_policy import plan,eliminate
from repair_map import diagnose
from score_selective import read
from pathlib import Path

def replay(rows):
    assert len(rows)==204
    stats={};oracle=Counter();costs={};cases=[]
    for i in range(16):
        g=order(i).index([1,2,3,0][i%4])
        rr=[r for r in rows if r["i"]==i]
        assert len(rr)==(15 if i<4 else 12)
        assert len({r["tokens"] for r in rr})==1
        tables={}
        for s in (0,1,-1):
            arm=[r for r in rr if r["sign"]==s]
            assert sorted(r["x"] for r in arm if not r["repeat"])==list(ALPH)
            assert sum(r["repeat"] for r in arm)==int(i<4)
            tables[s]=[ALPH.index(next(r["y"] for r in arm if r["x"]==x)) for x in ALPH]
            assert all(tables[s][ALPH.index(r["x"])]==ALPH.index(r["y"]) for r in arm)
        opts=[]
        for x in range(4):
            sign=1 if (x+i)%2==0 else -1
            opts.append([tables[s][x] for s in (0,sign,-sign)])
        adaptive=[next((v for v in o if v!=x),x) for x,o in enumerate(opts)]
        majority=[max(o,key=o.count) for o in opts]
        case=dict(i=i,g=g,options=opts)
        for name,t in zip(("base","plus","minus","majority","escape"),[*tables.values(),majority,adaptive]):
            z=diagnose(t,g)
            protected=t.copy()
            protected[g]=g
            p=diagnose(protected,g)
            wrong=sum(x==v and x!=g for x,v in enumerate(t))
            b=stats.setdefault(name,Counter())
            b.update(fixed=z["fixed"],wrong_fixed=wrong,departures=3-wrong,
                    repairs=t.count(g)-int(z["fixed"]),basin=z["basin"],
                    globally_correct=int(z["basin"]==4),edits=len(z["edits"]),
                    locked_basin=p["basin"],locked_global=int(p["basin"]==4),
                    locked_edits=len(p["edits"]))
            case[name]=t
        best=plan(opts,g)
        case["oracle"]=best
        oracle.update(reachable=best["reachable"],global_tasks=int(best["reachable"]==4),
                      redirects=len(best["traps"]),wrong_closed_states=sum(map(len,best["traps"])))
        for x in range(4):
            for name,fn in (("cyclic",lambda u:[]),("model",lambda u:opts[u])):
                result,rejected,q=eliminate(4,x,fn,lambda v:v==g)
                assert result==g and q<=3 and (x!=g or not rejected)
                costs.setdefault(name,Counter())[q]+=1
        cases.append(case)
    query={k:dict(hist=v,total=sum(n*m for n,m in v.items()),worst=max(v)) for k,v in costs.items()}
    return dict(scores=stats,oracle=oracle,queries=query,
        per_arm_tokens=sum(r["tokens"] for r in rows if r["sign"]==0),cases=cases)

if __name__=="__main__":
    import sys
    report=replay(read(Path(__file__).with_name("escape.jsonl")))
    if "--all" not in sys.argv:del report["cases"]
    print(json.dumps(report,indent=2))
