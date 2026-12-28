"""Exploratory example arm. Only archived question and initial draft enter prompts."""
import json,time
from pathlib import Path
from triage import tasks, CAPS, FORMAT
from conversation import Client,SYSTEM,execute
from chat_adapter import normalize

LESSON="""A past draft confused first and last Smith factors. If hard to verify mentally, follow these examples. Keep only results you can justify.
Largest Smith factor of [[45,30],[15,35]], draft 5:
CALL math_rank {"matrix":[[45,30],[15,35]]}
Signed determinant of [[31,17],[23,14]], draft 271:
CALL math_rank {"matrix":[[31,17],[23,14]]}
Smallest cutoff for 3*x+2 > 11 over 0..23, draft 3:
CALL math_threshold {"claim":"3*x+2 > 11","lower":0,"upper":23}
Obvious x >= 2 over 0..23, draft 2:
KEEP
Now review YOUR original question and draft. Respond only KEEP or CALL with the correct tool and your own JSON on one line."""

def run(req,path,model="local",source=None):
    rows=list(map(json.loads,Path(source or Path(__file__).with_name("triage.jsonl")).read_text(encoding="utf8").splitlines()))
    def msg(role,text): return dict(role=role,content=text)
    def ask(messages,j):
        start=time.monotonic()
        d=req("v1/chat/completions",dict(model=model,messages=messages,temperature=0,seed=739,
            chat_template_kwargs={"enable_thinking":False},max_tokens=CAPS[j],stream=False))
        c=d["choices"][0]
        u=d["usage"]
        assert u["completion_tokens"]<=CAPS[j] and u["prompt_tokens"]+CAPS[j]<=1536
        return dict(text=c["message"].get("content") or "",stop=c["finish_reason"],
            prompt=u["prompt_tokens"],completion=u["completion_tokens"],seconds=time.monotonic()-start)
    with Client() as client,Path(path).open("x",encoding="utf8") as out:
        for i,(q,r) in enumerate(zip(tasks(),rows,strict=True)):
            assert q==r["question"] and i==r["i"]
            history=[msg("system",SYSTEM),msg("user",q+" "+FORMAT),
                     msg("assistant",r["draft"]["text"]),msg("user",LESSON)]
            audit=ask(history,1)
            text=audit["text"]
            tool=execute(client,normalize(text) or text)
            feedback=""
            if tool["status"] in ("invalid","ok","error"):
                feedback="Tool response: "+tool.get("result","Invalid call.")+"\n"
            final=ask(history+[msg("assistant",text),msg("user",feedback+"Keep or correct your draft. "+FORMAT)],2)
            out.write(json.dumps(dict(i=i,audit=audit,tool=tool,final=final))+"\n")
            out.flush()
            print(i,flush=True)
