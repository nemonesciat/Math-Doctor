"""Paired closed-menu evaluation. Supply a llama.cpp-compatible request function."""
import json, random, time
from pathlib import Path
from diagnose import threshold

def tasks():
    rng=random.Random(147155)
    for family in ["linear","quadratic","residue"]:
        keys=[0,1,2,3]*2
        rng.shuffle(keys)
        for i,key in enumerate(keys):
            a=2+i
            b=rng.randrange(1,8)
            k=rng.randrange(3,13)
            if family=="linear":
                claim=f"{a}*x+{b} > {a*(k-1)+b}"
                ok=lambda x:a*x+b>a*(k-1)+b
            elif family=="quadratic":
                claim=f"x*x+{b} >= {k*k+b-rng.randrange(k)}"
                limit=int(claim.split()[-1])
                ok=lambda x:x*x+b>=limit
            else:
                claim=f"x % {a} != {b%a} or x >= {k}"
                ok=lambda x:x%a!=b%a or x>=k
            good=[t for t in range(17) if all(ok(x) for x in range(t,17))]
            if good[0]==0:
                claim=f"x % {a} != 0 or x >= {k}"
                good=[t for t in range(17) if all(x%a or x>=k for x in range(t,17))]
            target=min(good)
            opts=[target-1,target+1,target+2]
            rng.shuffle(opts)
            opts.insert(key,target)
            yield dict(family=family,claim=claim,options=opts,key=key)

def prompts(t, bad):
    pre=f"Integer x in 0..16. Claim: {t['claim']}.\n"
    post="Smallest k making claim true for all x >= k?\n"+" ".join(f"{i}: k={v}" for i,v in enumerate(t["options"]))+"\nOption number:"
    return [pre+h+"\n"+post for h in ("Choose the best answer.","Find the last failure and add one.",f"Last failing x is {bad}.")]

def run(req, path):
    tok=lambda s:req("tokenize",dict(content=s,add_special=True))["tokens"]
    digits=[tok(str(i))[-1] for i in range(4)]
    assert len(set(digits))==4
    rng=random.Random(5093)
    with Path(path).open("x",encoding="utf8") as out:
        for i,t in enumerate(tasks()):
            report=threshold(t["claim"],0,16)
            bad=report["largest_bad"][0]
            qs=prompts(t,bad)
            n=max(map(lambda q:len(tok(q)),qs))+2
            for arm in rng.sample(range(3),3):
                q=" ."*(n-len(tok(qs[arm]))-1)+"\n"+qs[arm]
                assert len(tok(q))==n
                start=time.monotonic()
                data=req("completion",dict(prompt=q,n_predict=1,temperature=1.,seed=739,
                    samplers=["temperature"],logit_bias=[[a,60] for a in digits],
                    n_probs=4,post_sampling_probs=True,cache_prompt=False))
                p={z["id"]:z["prob"] for z in data["completion_probabilities"][0]["top_probs"]}
                assert set(p)==set(digits) and abs(sum(p.values())-1)<1e-4 and data["tokens_predicted"]==1
                out.write(json.dumps(dict(i=i,arm=arm,prompt=q,tokens=n,seconds=time.monotonic()-start,
                    prob=[p[a] for a in digits],tool=report,**t))+"\n")
                out.flush()
            print(i,flush=True)
