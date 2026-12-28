"""Exploratory follow-up after position bias in the first pilot."""
import json, random
from pathlib import Path
from diagnose import threshold

def cases():
    rng=random.Random(51489)
    for f in range(3):
        keys=[0,1]*2
        rng.shuffle(keys)
        for i,key in enumerate(keys):
            a=i+3
            k=rng.randint(5,13)
            if f==0:
                claim=f"{a}*x-2 >= {a*k-2-rng.randrange(a)}"
                last=k-1
            elif f==1:
                claim=f"x*x-3 > {(k-1)**2-3+rng.randrange(k)}"
                last=k-1
            else:
                claim=f"x % {a} != 1 or x > {k}"
                last=1+a*((k-1)//a)
            yield dict(claim=claim,cutoff=last+key,family=f,truth=key)

def queries(t):
    bad=threshold(t["claim"],0,16)["largest_bad"][0]
    for reverse in [0,1]:
        for assisted in [0,1]:
            hint=f"Last failing x in 0..16 is {bad}." if assisted else "Check the interval carefully."
            yield reverse,assisted,(f"Integer x in 0..16. Claim: {t['claim']}.\n{hint}\n"
                f"Is the claim true for EVERY x >= {t['cutoff']} in this interval?\n"
                f"Yes = {1-reverse}. No = {reverse}.\nAnswer digit:")

def run(req,path):
    tok=lambda q:req("tokenize",dict(content=q,add_special=True))["tokens"]
    digits=[tok(str(i))[-1] for i in range(2)]
    rng=random.Random(411)
    with Path(path).open("x") as out:
        for i,t in enumerate(cases()):
            prompts=list(queries(t))
            n=max(len(tok(q)) for _,_,q in prompts)+2
            rng.shuffle(prompts)
            for rev,arm,q in prompts:
                prompt=" ."*(n-len(tok(q))-1)+"\n"+q
                assert len(tok(prompt))==n
                data=req("completion",dict(prompt=prompt,n_predict=1,temperature=1.,seed=739,
                    samplers=["temperature"],logit_bias=[[a,60] for a in digits],
                    n_probs=2,post_sampling_probs=True,cache_prompt=False))
                p={z["id"]:z["prob"] for z in data["completion_probabilities"][0]["top_probs"]}
                assert set(p)==set(digits) and abs(sum(p.values())-1)<1e-4 and data["tokens_predicted"]==1
                out.write(json.dumps(dict(i=i,arm=arm,reverse=rev,prompt=prompt,tokens=n,
                    prob=[p[a] for a in digits],**t))+"\n")
                out.flush()
            print(i,flush=True)
