"""Layer sensitivity on existing base questions. No new tuning."""
from score_signature import ALPH,ARMS,ROOT,order
from score_selective import read
from collections import Counter

def analyze():
    rows=read(ROOT/"middle.jsonl")
    assert len(rows)==48
    rows+=read(ROOT/"self.jsonl")
    assert len(rows)==64
    rows+=[r for r in read(ROOT/"signatures.jsonl") if r["arm"]=="plain" and not r["repeat"] and r["v"]==0]
    result={}
    ids={}
    for arm in (*ARMS,"self"):
        arm_rows=sorted([r for r in rows if r["arm"]==arm],key=lambda r:r["i"])
        assert [r["i"] for r in arm_rows]==list(range(16))
        assert all(r["v"]==0 and not r["repeat"] for r in arm_rows)
        ids[arm]=[order(r["i"],0)[ALPH.index(r["y"])] for r in arm_rows]
        counter=Counter()
        for i,(a,b) in enumerate(zip(ids["plain"],ids[arm])):
            g=(i+1)%4
            counter.update(correct=b==g,changes=a!=b,gains=a!=g==b,losses=a==g!=b)
        counter["tokens"]=sum(r["tokens"] for r in arm_rows)
        result[arm]=dict(counter)
    for arms in (ARMS[:3],("plain","random"),("plain","self"),ARMS,(*ARMS,"self")):
        result["oracle "+",".join(arms)]=sum(any(ids[a][i]==(i+1)%4 for a in arms) for i in range(16))
    return result
if __name__=="__main__":print(analyze())
