"""A temporary activation perturbation. No fitting or model writes. Requires NumPy."""
import json,struct
from pathlib import Path
from basins import ALPH,prompt

def vector(path,sign):
    import numpy as np
    def pack(t,*x):return struct.pack("<"+t,*x)
    def s(x):return pack("Q",len(x))+x.encode("ascii")
    h=pack("4sIQQ",b"GGUF",3,40,1)+s("general.architecture")+pack("I",8)+s("controlvector")
    v=np.random.default_rng(917).normal(size=2048)
    v=(sign*v/np.linalg.norm(v)).astype("<f4")
    for j in range(40):h+=s(f"direction.{j+1}")+pack("IQIQ",1,2048,0,j*8192)
    Path(path).write_bytes(h+bytes(-len(h)%32)+v.tobytes()*40)

def sample(req,source,dest,sign):
    rows=list(map(json.loads,Path(source).read_text(encoding="utf8").splitlines()))
    with Path(dest).open("x",encoding="utf8") as f:
        for r in rows:
            i=r["i"]
            if r["repeat"] or r["d"]!=ALPH[(i%4+1-i//4)%4]:continue
            p=prompt(i,r["card"],r["d"])
            res=req("completion",dict(prompt=p,temperature=0,seed=739,grammar="root ::= [ABCD]",
                n_predict=1,cache_prompt=False))
            assert res["tokens_evaluated"]==r["tokens"] and res["content"] in list(ALPH)
            f.write(json.dumps(dict(i=i,arm=r["arm"],d=r["d"],sign=sign,y=res["content"],tokens=r["tokens"]))+"\n")
            f.flush()
