"""Select in semantic coordinates first. Evaluate only after choices are frozen."""
from collections import Counter
from pathlib import Path
import json,random,itertools
from signature_trial import ARMS,ALPH,order
ROOT=Path(__file__).resolve().parent

def mode(v):return max(v,key=v.count)
def select(x):
    # No labels. Each entry contains four decoded operation IDs.
    rng=random.Random(113)
    policies={a:[] for a in (*ARMS,"adaptive","random_arm","pooled")}
    chosen=[]
    for views in x:
        a=max(ARMS,key=lambda a:views[a].count(mode(views[a])))
        chosen.append(a)
        for k in ARMS:policies[k].append(mode(views[k]))
        policies["adaptive"].append(mode(views[a]))
        policies["random_arm"].append(mode(views[rng.choice(ARMS)]))
        policies["pooled"].append(mode(sum((views[k] for k in ARMS),[])))
    return chosen,policies

def score(rows):
    assert len(rows)==272
    x=[]
    for i in range(16):
        d={}
        for a in ARMS:
            r=[z for z in rows if z["arm"]==a and z["i"]==i]
            assert len(r)==4+int(i<4)
            seq=[z for z in sorted(r,key=lambda z:z["v"]) if not z["repeat"]]
            assert [z["v"] for z in seq]==list(range(4))
            d[a]=[order(i,z["v"])[ALPH.index(z["y"])] for z in seq]
            assert all(z["y"]==seq[z["v"]]["y"] for z in r if z["repeat"])
        x.append(d)
    for i in range(16):
        for v in range(4):assert len({z["tokens"] for z in rows if z["i"]==i and z["v"]==v})==1
    chosen,policies=select(x)
    gold=[(i+1)%4 for i in range(16)]
    base=[r["plain"][0] for r in x]
    def results(y):
        return dict(score=sum(a==b for a,b in zip(y,gold)),
                    repairs=sum(a!=g==b for a,b,g in zip(base,y,gold)),
                    losses=sum(a==g!=b for a,b,g in zip(base,y,gold)))
    def summary(a):
        q=[r[a] for r in x]
        return dict(first=results([v[0] for v in q]),
            views=[sum(v[j]==g for v,g in zip(q,gold)) for j in range(4)],
            consistent=[sum(v[j]==v[0] for v in q) for j in range(1,4)],
            unanimous=sum(len(set(v))==1 for v in q),
            unanimously_wrong=sum(len(set(v))==1 and v[0]!=g for v,g in zip(q,gold)))
    axes={"contrast":["contrast","inverse"],"random":["random"]}
    oracle={}
    for k in range(3):
        for sub in itertools.combinations(axes,k):
            avail=["plain"]+sum((axes[z] for z in sub),[])
            oracle[str(sub)]=sum(any(row[a][0]==g for a in avail) for row,g in zip(x,gold))
    return dict(tokens=sum(z["tokens"] for z in rows if z["arm"]=="plain"),
        arms={a:summary(a) for a in ARMS},selected=Counter(chosen),
        policies={k:results(v) for k,v in policies.items()},oracle=oracle,
        adaptive_vs_plain_vote=Counter("gain" if b==g else "loss" if a==g else "other"
              for a,b,g in zip(policies["plain"],policies["adaptive"],gold) if a!=b))
if __name__=="__main__":
    print(json.dumps(score(list(map(json.loads,(ROOT/"signatures.jsonl").read_text().splitlines()))),indent=2))
