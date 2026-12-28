"""Pilot D. No answers or correctness feedback in this runner."""
import itertools
import json
import random
import time
from pathlib import Path
from conversation import SYSTEM, MENU, Client, execute
from chat_adapter import normalize

CAPS=(20,56,20)
ARMS=("hand","free","coached")
FORMAT="Start with ANSWER: followed by one integer. No explanation."

def tasks():
    det=[[[4,1],[2,3]],[[29,17],[34,20]],[[5,10],[2,4]],[[43,32],[26,19]],[[7,0],[9,6]],[[27,16],[38,23]]]
    smith=[[[2,0],[0,8]],[[14,21],[35,28]],[[1,0],[0,9]],[[18,30],[24,54]],[[4,0],[0,4]],[[42,12],[30,54]]]
    claims=["x >= 7","x % 4 != 1 or x > 15","2*x > 10","(x-6)*(x-19) >= 0","x+2 >= 15","x*x+13 >= 340"]
    for i in range(6):
        yield f"Find the signed determinant of {det[i]}."
        yield f"Find the largest positive Smith factor over the integers of {smith[i]}."
        yield f"Find the smallest integer k in 0..23 such that {claims[i]} for every integer x from k through 23 inclusive. % means remainder."

def policy(arm):
    if arm=="hand":
        return "Audit your draft by hand. Check the arithmetic, signs, and boundary cases. No tools. Give a short review."
    rule=("Use a tool if there is a risk of cancellation, a nontrivial gcd or an endpoint error. "
          "Keep an obvious result. Do not change a draft without specific contrary evidence."
          if arm=="coached" else
          "Choose whether to use a tool to check your work. Decide independently.")
    return rule+" Reply KEEP or CALL tool_name JSON on one line, without formatting or explanation. "+MENU

def run(req,path,model="local"):
    def ask(hist,j):
        start=time.monotonic()
        d=req("v1/chat/completions",dict(model=model,messages=hist,temperature=0,seed=739,
            chat_template_kwargs={"enable_thinking":False},max_tokens=CAPS[j],stream=False))
        choice=d["choices"][0]
        u=d["usage"]
        assert u["completion_tokens"]<=CAPS[j] and u["prompt_tokens"]+CAPS[j]<=1536
        return dict(text=choice["message"].get("content") or "",stop=choice["finish_reason"],
            prompt=u["prompt_tokens"],completion=u["completion_tokens"],seconds=time.monotonic()-start)
    def msg(role,text):return dict(role=role,content=text)
    rng=random.Random(9224)
    orders=list(itertools.permutations(ARMS))*3
    rng.shuffle(orders)
    with Client() as client,Path(path).open("x",encoding="utf8") as f:
        for i,q in enumerate(tasks()):
            h=[msg("system",SYSTEM),msg("user",q+" "+FORMAT)]
            draft=ask(h,0)
            h.append(msg("assistant",draft["text"]))
            arms={}
            for arm in orders[i]:
                history=h+[msg("user",policy(arm))]
                audit=ask(history,1)
                s=audit["text"]
                if arm=="hand":
                    tool={"status":"disabled"}
                else:
                    tool=execute(client,normalize(s) or s)
                feedback=""
                if tool["status"] in ("invalid","ok","error"):
                    feedback="Tool response: "+tool.get("result","Invalid call.")+"\n"
                final=ask(history+[msg("assistant",s),msg("user",feedback+"Keep or correct your draft. "+FORMAT)],2)
                arms[arm]=dict(audit=audit,tool=tool,final=final)
            f.write(json.dumps(dict(i=i,question=q,draft=draft,arms=arms))+"\n")
            f.flush()
            print("completed",i+1,flush=True)
