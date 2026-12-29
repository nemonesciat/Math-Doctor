"""Embedding-only follow-up. Save a normalized Gram matrix, no raw activations."""
import json,re
from pathlib import Path
from signature_trial import prompt,NAMES,M
from transfer import LABELS
def texts():
    for v in range(4):
        for i in range(16):
            yield prompt(i,v)
    for v in (0,1):
        for i in range(16):
            yield "Find the "+NAMES[i%4][v]+" for M="+str(M[i])+". Requested operation:"
    for name in LABELS:yield "Find the "+name+" for M. Requested operation:"

def measure(req,path):
    import numpy as np
    vec=[]
    for i,p in enumerate(texts()):
        ids=req("tokenize",dict(content=p,add_special=True,parse_special=True))["tokens"]
        h=req("embeddings",dict(content=ids,embd_normalize=-1))[0]["embedding"]
        assert len(h)==len(ids) and len(h[-1])==2048
        v=np.array(h[-1])
        assert np.isfinite(v).all() and np.linalg.norm(v)>0
        vec.append(v/np.linalg.norm(v))
        if i%10==9:print(i+1,flush=True)
    x=np.stack(vec)
    with Path(path).open("x",encoding="utf8") as f:
        json.dump((x@x.T).round(9).tolist(),f,separators=(",",":"))
        f.write("\n")

def assess(g):
    assert len(g)==100 and all(len(r)==100 for r in g)
    assert all(abs(g[i][i]-1)<1e-7 for i in range(100))
    assert all(g[i][j]==g[j][i] for i in range(100) for j in range(100))
    scores=[]
    # Post-hoc control. Can shared surface wording explain the matches?
    terms=[set(re.findall("[a-z]+",p.lower())) for p in texts()]
    def jac(i,j):return len(terms[i]&terms[j])/len(terms[i]|terms[j])
    for b in range(6):
        neighbors=[];anchors=[];word=[];word_anchor=[]
        for i in range(16):
            row=g[16*b+i]
            ref=0 if b<4 else 64
            j=max((j for j in range(16) if j!=i),key=lambda j:row[ref+j])
            neighbors.append(j)
            word.append(max((k for k in range(16) if k!=i),key=lambda k:jac(b*16+i,ref+k)))
            word_anchor.append(max(range(4),key=lambda k:jac(b*16+i,96+k)))
            anchors.append(max(range(4),key=lambda k:row[96+k]))
        scores.append(dict(operation=sum(j%4==i%4 for i,j in enumerate(neighbors)),
            draft=sum((j%4+j//4)%4==(i%4+i//4)%4 for i,j in enumerate(neighbors)),
            anchor=sum(j==(i+1)%4 for i,j in enumerate(anchors)),
            lexical=sum(j%4==i%4 for i,j in enumerate(word)),
            lexical_anchor=sum(j==(i+1)%4 for i,j in enumerate(word_anchor)),
            anchor_choices=[anchors.count(j) for j in range(4)]))
    return scores
if __name__=="__main__":
    print(assess(json.loads(Path(__file__).with_name("cosines.json").read_text())))
