"""Exploratory replay of final answers only after unwrapping Markdown calls."""
import json
from pathlib import Path
from conversation import Client, execute, instruction, SYSTEM, FORMAT, FINAL, CAPS
from chat_adapter import normalize

def rerun(req, path, source=None, model="local"):
    source=Path(source) if source else Path(__file__).with_name("chat.jsonl")
    rows=[json.loads(s) for s in source.read_text(encoding="utf8").splitlines()]
    with Client() as client, Path(path).open("x",encoding="utf8") as out:
        for r in rows:
            branch=r["arms"]["doctor"]
            audit=branch["audit"]["text"]
            normalized=normalize(audit)
            if not normalized or branch["tool"]["status"] not in ("invalid","skip"):
                continue
            tool=execute(client,normalized)
            response="Tool response: "+tool.get("result","Invalid call.")+"\n"
            messages=[dict(role=role,content=text) for role,text in [
                ("system",SYSTEM),("user",r["question"]+" "+FORMAT),
                ("assistant",r["draft"]["text"]),("user",instruction("doctor")),
                ("assistant",audit),("user",response+FINAL)]]
            d=req("v1/chat/completions",dict(model=model,messages=messages,temperature=0,seed=739,
                     chat_template_kwargs={"enable_thinking":False},max_tokens=CAPS[2],stream=False))
            choice=d["choices"][0]
            u=d["usage"]
            assert u["prompt_tokens"]+CAPS[2]<=1536 and u["completion_tokens"]<=CAPS[2]
            final=dict(text=choice["message"].get("content") or "",stop=choice["finish_reason"],
                       prompt=u["prompt_tokens"],completion=u["completion_tokens"])
            out.write(json.dumps(dict(i=r["i"],tool=tool,final=final))+"\n")
            out.flush()
            print("replayed",r["i"],flush=True)
