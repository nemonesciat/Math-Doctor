"""Frozen one-digit arithmetic probes. Generation receives no solutions."""
from pathlib import Path
import random
import json

OPS = ("determinant", "permanent (ad+bc in row-major order)",
       "sum of entries", "sum of squares of the entries")
ARMS = ("plain", "contrast", "r917", "r918")

def views(m):
    a,b,c,d=m
    return (m,(b,a,d,c),tuple(2*x%7 for x in m))

def prompt(k,m):
    a,b,c,d=m
    return (f"<|im_start|>user\nCompute the {OPS[k]} of [[{a},{b}],[{c},{d}]] "
            "modulo 7. Reply with one digit from 0 to 6.<|im_end|>\n"
            "<|im_start|>assistant\n<think>\n\n</think>\n\n")

def run(req,arm,path):
    data=json.loads(Path(__file__).with_name("orbit_items.json").read_text())
    order=list(range(len(data)))
    random.Random(176).shuffle(order)
    with Path(path).open("x",encoding="utf8") as file:
        for i in order:
            k,m=data[i]
            for j in range(3+int(i<4)):
                v=(j+i)%3
                r=req("completion",dict(prompt=prompt(k,views(m)[v]),temperature=0,
                      seed=739,grammar="root ::= [0-6]",n_predict=1,cache_prompt=True))
                assert r["content"] in list("0123456")
                print(json.dumps(dict(arm=arm,i=i,v=v,y=int(r["content"]),tokens=r["tokens_evaluated"],repeat=j==3)),file=file,flush=True)
            print(arm,i,flush=True)

def vector(path,arm,contrast):
    import numpy as np
    from signature_trial import write_vector
    u=contrast if arm=="contrast" else np.random.default_rng(int(arm[1:])).normal(size=2048)
    write_vector(path,"contrast",u)
