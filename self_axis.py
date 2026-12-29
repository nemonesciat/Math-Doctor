"""Post-hoc axis from unlabeled historical choices. No training."""
from pathlib import Path
import json
from escape import prompt

def pairs():
    rows=[r for r in map(json.loads,Path(__file__).with_name("escape.jsonl").read_text().splitlines())
          if not r["repeat"] and r["sign"]==0]
    for i in range(16):
        group=[r for r in rows if r["i"]==i]
        moves=[r for r in group if r["x"]!=r["y"]]
        stays=[r for r in group if r["x"]==r["y"]]
        if moves and stays:yield i,moves[0]["x"],stays[0]["x"]

def direction(req):
    import numpy as np
    diff=[]
    for i,a,b in list(pairs())[:8]:
        h=[]
        for c in (a,b):
            ids=req("tokenize",dict(content=prompt(i,c),add_special=True,parse_special=True))["tokens"]
            u=np.array(req("embeddings",dict(content=ids,embd_normalize=-1))[0]["embedding"][-1])
            assert u.shape==(2048,) and np.isfinite(u).all()
            h.append(u/np.linalg.norm(u))
        diff.append(h[0]-h[1])
    u=np.mean(diff,axis=0)
    return u/np.linalg.norm(u)
