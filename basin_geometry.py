"""Separate representation pass. Store distances only in the public record."""
import math, json
from pathlib import Path
from basins import ALPH,prompt

def distance(u,v):
    return math.dist(u,v)
def measure(req,source,out):
    rows=list(map(json.loads,Path(source).read_text(encoding="utf8").splitlines()))
    for i in range(16):
        for a in range(2):
            dest=out/f"g{i}_{a}.json"
            if dest.exists():continue
            vectors=[]
            for c in ALPH:
                r,=[r for r in rows if (r["i"],r["arm"],r["d"],r["repeat"])==(i,a,c,False)]
                p=prompt(i,r["card"],c)
                ids=req("tokenize",dict(content=p,add_special=True,parse_special=True))["tokens"]
                assert len(ids)==r["tokens"],(len(ids),r["tokens"])
                h=req("embeddings",dict(content=ids,embd_normalize=-1))[0]["embedding"]
                assert len(h)==len(ids) and len(h[-1])==2048,(len(h),len(ids))
                norm=math.hypot(*h[-1])
                assert math.isfinite(norm) and norm>0
                vectors.append([x/norm for x in h[-1]])
            d=[[distance(u,v) for v in vectors] for u in vectors]
            dest.write_text(json.dumps(dict(i=i,arm=a,dist=d)),encoding="utf8")
            print(i,a,flush=True)
