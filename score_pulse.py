from collections import Counter
from score_basins import summarize, ROOT, read, ALPH
from repair_map import orbit

def compare():
    rows=read(ROOT/"basins.jsonl")
    cases=summarize(rows)["cases"]
    data=read(ROOT/"pulses.jsonl")
    y={(r["arm"],r["i"],r["sign"]):ALPH.index(r["y"]) for r in data}
    assert len(data)==len(y)==96
    counts=[Counter(),Counter()]
    for r in data:
        a,i=r["arm"],r["i"]
        c=cases[2*i+a]
        t,g=c["table"],c["target"]
        assert r["d"]==ALPH[g]
        assert r["tokens"]==next(b["tokens"] for b in rows if (b["i"],b["arm"])==(i,a))
        base=y[a,i,0]
        z=y[a,i,r["sign"]]
        v=counts[a]
        if r["sign"]==0:
            v["discrepancies"]+=int(base!=t[g])
            continue
        v["changes"]+=int(z!=base)
        if base==g==t[g]:
            v["stable_trials"]+=1
            if z!=g:
                v["dislodged"]+=1
                v["recovered"]+=int(orbit(t,z)[1]=={g})
        elif base!=g and z==g:v["transient_fixes"]+=1
    return [dict(c) for c in counts]
if __name__=="__main__":print(compare())
