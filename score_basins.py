"""Replay finite choice dynamics and an optional separate embedding pass."""
import json, sys, statistics as st
from collections import Counter
from pathlib import Path
from basins import ALPH,M,order
from repair_map import diagnose
from score_selective import read
ROOT=Path(__file__).resolve().parent
SUB=(0,5,10,15)
def summarize(rows,geometry=None):
    assert len(rows)==136
    geo={(r["i"],r["arm"]):r["dist"] for r in geometry or []}
    if geometry is not None:assert len(geo)==len(geometry)==32
    cases=[]
    for i in range(len(M)):
        g=order(i).index([1,2,3,0][i%4])
        assert len({r["tokens"] for r in rows if r["i"]==i})==1
        for a in range(2):
            rr=[r for r in rows if (r["i"],r["arm"])==(i,a)]
            assert len(rr)==4+int(i in SUB)
            assert sorted(r["d"] for r in rr if not r["repeat"])==list(ALPH)
            t=[ALPH.index(next(r["y"] for r in rr if r["d"]==c and not r["repeat"])) for c in ALPH]
            assert all(t[ALPH.index(r["d"])]==ALPH.index(r["y"]) for r in rr if r["repeat"])
            z=diagnose(t,g)
            c=dict(i=i,arm=a,target=g,table=t,**z,
                repairs=sum(x!=g and t[x]==g for x in range(4)),
                cyclic=any(len(b)>1 for b in z["cycles"]),
                wrong_global=len(z["cycles"])==1 and len(z["cycles"][0])==1 and not z["fixed"])
            if geo:
                d=geo[i,a]
                def shift(k):return st.mean(d[t[x]][k]-d[x][k] for x in range(4) if x!=k)
                def spread(v):return st.mean(d[v[x]][v[y]] for x in range(4) for y in range(x))
                c.update(correct_shift=shift(g),false_shift=st.mean(shift(x) for x in range(4) if x!=g),
                   before=spread(range(4)),after=spread(t))
            cases.append(c)
    out=[]
    for a in range(2):
        cc=[c for c in cases if c["arm"]==a]
        z={k:sum(c[k] for c in cc) for k in ("basin","fixed","repairs","cyclic","wrong_global")}
        z["global"]=sum(c["basin"]==4 for c in cc)
        z["edit_count"]=sum(len(c["edits"]) for c in cc)
        z["families"]=[sum(c["basin"]==4 for c in cc[j::4]) for j in range(4)]
        z["tokens"]=sum(r["tokens"] for r in rows if r["arm"]==a)
        z["outputs"]=Counter(x for c in cc for x in c["table"])
        if geo:
            for k in ("correct_shift","false_shift","before","after"):z[k]=st.mean(c[k] for c in cc)
            for correct in (True,False):
                shifts=[]
                for c in cc:
                    d=geo[c["i"],a]
                    for g in range(4):
                        if (g==c["target"])!=correct:continue
                        for x,y in enumerate(c["table"]):
                            if len({x,y,g})==3:shifts.append(d[y][g]-d[x][g])
                z["nonlanding_"+("correct" if correct else "false")]=dict(
                    n=len(shifts),closer=sum(x<0 for x in shifts),
                    mean=st.mean(shifts) if shifts else None)
        out.append(z)
    return dict(summary=out,cases=cases)
if __name__=="__main__":
    p=ROOT/"distances.jsonl"
    result=summarize(read(ROOT/"basins.jsonl"),read(p) if p.exists() else None)
    print(json.dumps(result if "--all" in sys.argv else result["summary"],indent=2))
