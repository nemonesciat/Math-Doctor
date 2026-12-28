"""Pilot G. No answer labels in the sampler. One frozen next-token decision."""
import itertools,json,random,time
from pathlib import Path
from transfer import LABELS,RULES
ALPH="ABCD"
NEUTRAL="Study the question carefully. Read all the options. Check the signs and the dimensions. Work through each part of the problem before choosing. Use the requested quantity and verify your answer."
M=[
[[4,0],[0,20]],[[1,2,1],[2,4,2]],[[3,6],[9,3]],[[4,9],[3,7]],
[[10,4],[2,8]],[[1,1,0,2],[2,1,1,3]],[[6,0],[0,24]],[[8,7],[9,6]],
[[15,10],[5,20]],[[1,2,0],[2,1,1],[3,3,1]],[[8,4],[12,10]],[[2,7],[4,14]],
[[8,12],[4,16]],[[1,1,2],[0,2,1],[0,0,3]],[[9,6],[6,12]],[[11,6],[5,3]]]
def question(i):
    return ["Largest Smith factor over Z","Dimension of the right kernel over Q",
        "Largest Smith factor plus the right kernel dimension computed after adding a zero column",
        "Signed determinant"][i%4]+" of "+str(M[i])
def order(i):
    return [(j+i//4)%4 for j in range(4)]
def prompt(i,card,draft):
    opts=" ".join(c+"="+LABELS[k]+"." for c,k in zip(ALPH,order(i)))
    return ("<|im_start|>user\n"+card+"\n"+opts+"\nTask: "+question(i)+
        ".\nProvisional choice: "+draft+". Keep or change it. Return only the correct operation letter.<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n")
def cards(req):
    def n(c):return len(req("tokenize",dict(content=prompt(0,c,"A"),add_special=True,parse_special=True))["tokens"])
    a,b=NEUTRAL,RULES
    for _ in range(40):
        if n(a)==n(b):return [a,b]
        if n(a)<n(b):a+=" ."
        else:b+=" ."
    raise RuntimeError("unmatched prompts")
def sample(req,path):
    cs=cards(req)
    ids=list(range(16))
    random.Random(140).shuffle(ids)
    with Path(path).open("x",encoding="utf8") as f:
        for i in ids:
            for arm in [i%2,1-i%2]:
                for j in range(4+int(i in (0,5,10,15))):
                    d=ALPH[(i+j)%4]
                    p=prompt(i,cs[arm],d)
                    t=time.monotonic()
                    r=req("completion",dict(prompt=p,temperature=0,seed=739,grammar="root ::= [ABCD]",
                          n_predict=1,cache_prompt=True))
                    y=r["content"]
                    assert y in list(ALPH)
                    f.write(json.dumps(dict(i=i,arm=arm,d=d,y=y,repeat=j==4,card=cs[arm],
                        tokens=r["tokens_evaluated"],seconds=time.monotonic()-t))+"\n")
                    f.flush()
            print(i,flush=True)
