"""Pilot H. Frozen one-token probes. No requested operation IDs in model calls."""
from basins import ALPH
from transfer import LABELS,RULES
import json,random
from pathlib import Path
M=[
[[6,0],[0,30]],[[2,3,5],[4,6,10]],[[10,6],[4,8]],[[13,8],[8,5]],
[[6,4],[2,10]],[[1,2,0,0],[0,1,1,2]],[[7,0],[0,21]],[[5,9],[8,14]],
[[12,3],[9,6]],[[1,1,0],[0,2,1],[1,3,1]],[[2,8],[6,4]],[[9,6],[6,4]],
[[6,12],[9,3]],[[1,0,1],[2,3,0],[0,1,1]],[[10,5],[15,20]],[[9,4],[6,3]]]
def question(i):
    task=["Find the largest positive invariant in Smith normal form over Z",
          "Compute the dimension of the solution space for Mx=0 over Q",
          "Add the largest Smith factor over Z of M to the right nullity over Q of M with one zero column appended",
          "Compute the determinant, keeping its sign"][i%4]
    return task+" for M="+str(M[i])
def order(i):
    base=[[2,0,3,1],[3,1,2,0],[1,3,0,2],[0,2,1,3]][i%4]
    return base[i//4:]+base[:i//4]
def prompt(i,d):
    menu=" ".join(c+"="+LABELS[k]+"." for c,k in zip(ALPH,order(i)))
    return ("<|im_start|>user\n"+RULES+"\n"+menu+"\nTask: "+question(i)+
       ".\nProvisional choice: "+d+". Keep or change it. Return only the correct operation letter.<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n")
def run(req,path,sign):
    ids=list(range(16))
    random.Random(877).shuffle(ids)
    with Path(path).open("x",encoding="utf8") as f:
        for i in ids:
            for j in range(4+int(i in [0,1,2,3])):
                d=ALPH[(i+j)%4]
                r=req("completion",dict(prompt=prompt(i,d),temperature=0,seed=739,grammar="root ::= [ABCD]",n_predict=1,cache_prompt=True))
                assert r["content"] in list(ALPH)
                f.write(json.dumps(dict(i=i,sign=sign,x=d,y=r["content"],repeat=j==4,tokens=r["tokens_evaluated"]))+"\n")
                f.flush()
            print(i,flush=True)
