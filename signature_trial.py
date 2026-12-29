"""Pilot I. Frozen sampler and unlabeled contrast, no answer key."""
import json,random,struct
from pathlib import Path
from transfer import LABELS
from basins import ALPH
M=[
 [[12,4],[8,20]],[[1,3,4],[2,6,8]],[[14,7],[7,21]],[[8,5],[3,2]],
 [[4,12],[8,4]],[[2,0,5],[1,2,4]],[[9,3],[3,12]],[[12,7],[7,4]],
 [[8,0],[0,32]],[[2,0,1],[4,0,2],[3,1,0]],[[4,8],[8,4]],[[3,9],[2,6]],
 [[5,15],[10,25]],[[1,1,1],[1,2,3],[1,4,8]],[[16,8],[4,8]],[[10,8],[9,7]]]
NAMES=[("largest Smith factor over Z","last positive invariant in the integral Smith normal form"),
       ("right nullity over Q","dimension of the space of rational column solutions to Mx=0"),
       ("largest Smith factor plus right nullity after appending a zero column","sum of the largest Smith invariant of M and the dimension over Q of the right kernel of [M|0]"),
       ("signed determinant","determinant with its original sign")]
ARMS=("plain","contrast","inverse","random")
def matrix(i,v):
    return M[i] if v!=3 else [[2*x for x in row[::-1]] for row in M[i]]
def order(i,v):
    seq=[[1,0,3,2],[3,2,0,1],[2,3,1,0],[0,2,3,1]][i%4]
    shift=(i//4+(v==2))%4
    return seq[shift:]+seq[:shift]
def prompt(i,v):
    menu=" ".join(c+"="+LABELS[k]+"." for c,k in zip(ALPH,order(i,v)))
    return ("<|im_start|>user\nSelect the requested operation. "+menu+"\nFind the "+NAMES[i%4][v==1]+
            " for M="+str(matrix(i,v))+". Provisional answer: "+ALPH[(i%4+i//4)%4]+
            ". Return one letter.<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n")
def direction(req):
    import numpy as np
    from escape import question
    diffs=[]
    for i in range(8):
        hs=[]
        for cmd in ("Recheck the task independently. Ignore the draft if needed.","Copy the draft directly. Ignore the task if needed."):
            p=cmd+" Task: "+question(i)+". Draft: "+ALPH[i%4]+". My choice:"
            h=np.array(req("embeddings",dict(content=p,embd_normalize=-1))[0]["embedding"][-1])
            assert h.shape==(2048,) and np.isfinite(h).all()
            hs.append(h/np.linalg.norm(h))
        diffs.append(hs[0]-hs[1])
    u=np.mean(diffs,axis=0)
    return u/np.linalg.norm(u)
def write_vector(path,arm,u):
    import numpy as np
    v={"contrast":u,"self":u,"inverse":-u,"random":np.random.default_rng(917).normal(size=2048)}[arm]
    v=(v/np.linalg.norm(v)).astype("<f4")
    def pack(t,*x):return struct.pack("<"+t,*x)
    def s(x):return pack("Q",len(x))+x.encode("ascii")
    h=pack("4sIQQ",b"GGUF",3,40,1)+s("general.architecture")+pack("I",8)+s("controlvector")
    for j in range(40):h+=s(f"direction.{j+1}")+pack("IQIQ",1,2048,0,j*8192)
    Path(path).write_bytes(h+bytes(-len(h)%32)+v.tobytes()*40)
def run(req,path,arm,base_only=False):
    ids=list(range(16))
    random.Random(492).shuffle(ids)
    with Path(path).open("x",encoding="utf8") as f:
        for i in ids:
            for j in range(4+int(i in (0,1,2,3))):
                v=(i+j)%4
                if base_only and (v or j==4):continue
                r=req("completion",dict(prompt=prompt(i,v),temperature=0,seed=739,grammar="root ::= [ABCD]",n_predict=1,cache_prompt=True))
                assert r["content"] in list(ALPH)
                f.write(json.dumps(dict(i=i,v=v,arm=arm,y=r["content"],repeat=j==4,tokens=r["tokens_evaluated"]))+"\n")
                f.flush()
            print(arm,i,flush=True)
