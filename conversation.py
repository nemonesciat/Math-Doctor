"""Branch a shared assistant draft into two equal-cap review conversations."""
import json, random, re, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MENU = ("math_rank {\u0022matrix\u0022:[[1,2],[3,4]]} gives determinant and Smith factors. "
        'math_threshold {"claim":"x>2","lower":0,"upper":9} gives the minimum cutoff.')
SYSTEM = "You are a mathematics assistant. Respond directly in concise English. Put the answer first."
FORMAT = "Begin with ANSWER: followed by one integer. Give one short justification."
FINAL = "Now keep or correct your draft. "+FORMAT
CAPS = [48,80,64]

def questions():
    mats=[[[16,12],[28,36]],[[3,8],[2,5]],[[45,30],[15,35]],[[27,18],[12,21]]]
    dets=[[[13,7],[4,3]],[[31,17],[23,14]],[[18,24],[12,16]],[[26,37],[19,28]]]
    claims=["3*x+2 > 11","x*x + 4 >= 197","x % 5 != 2 or x > 18","(x-3)*(x-11) >= 0"]
    for i in range(4):
        yield f"Find the signed determinant of {dets[i]}."
        yield f"Find the largest positive Smith factor over the integers of {mats[i]}."
        yield f"Find the smallest integer k in 0..23 such that {claims[i]} for every integer x from k through 23 inclusive. % means remainder."

def instruction(arm):
    if arm=="doctor":
        return ("Audit your draft. You decide whether to call a tool. If useful reply only CALL followed by the tool name and JSON with your own arguments. Available: "+MENU+" Otherwise review by hand.")
    return ("Audit your draft independently by hand. No tools are available. Recompute using the original inputs, check boundary cases and sign, and identify any error before the final answer.")

class Client:
    def __enter__(self):
        self.p=subprocess.Popen([sys.executable,"-I",str(ROOT/"server.py")],stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,text=True,encoding="utf8",creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
        self.i=0
        self.rpc("initialize",dict(protocolVersion="2025-06-18",capabilities={},clientInfo=dict(name="pilot",version="1")))
        self.p.stdin.write('{"jsonrpc":"2.0","method":"notifications/initialized"}\n')
        names={t["name"] for t in self.rpc("tools/list",{})["tools"]}
        assert {"math_rank","math_threshold"} <= names
        return self

    def rpc(self,method,params):
        self.i+=1
        self.p.stdin.write(json.dumps(dict(jsonrpc="2.0",method=method,id=self.i,params=params))+"\n")
        self.p.stdin.flush()
        r=json.loads(self.p.stdout.readline())
        assert r["id"]==self.i
        return r["result"]

    def __exit__(self,*exc):
        self.p.stdin.close()
        self.p.wait(15)
        self.p.stdout.close()

def execute(client, text):
    m=re.match(r"^CALL\s+(\w+)\s+(.+)",text.strip(),re.S)
    if not m:
        return {"status":"invalid" if text.strip().startswith("CALL") else "skip"}
    name,raw=m.groups()
    try:
        args=json.loads(raw)
        if name not in {"math_rank","math_threshold"} or not isinstance(args,dict):
            raise ValueError
    except ValueError:
        return {"status":"invalid"}
    start=time.monotonic()
    r=client.rpc("tools/call",dict(name=name,arguments=args))
    value=r["content"][0]["text"]
    return dict(name=name,args=args,status="error" if r["isError"] else "ok",
                result=value[:1200],seconds=time.monotonic()-start)

def run(req,path,model="local"):
    def ask(hist,stage):
        start=time.monotonic()
        d=req("v1/chat/completions",dict(model=model,messages=hist,temperature=0,seed=739,
              chat_template_kwargs={"enable_thinking":False},max_tokens=CAPS[stage],stream=False))
        choice=d["choices"][0]
        msg=choice["message"].get("content") or ""
        u=d["usage"]
        assert u["completion_tokens"]<=CAPS[stage] and u["prompt_tokens"]+CAPS[stage]<=1536
        return dict(text=msg,stop=choice["finish_reason"],seconds=time.monotonic()-start,
                    prompt=u["prompt_tokens"],completion=u["completion_tokens"])
    def msg(role,content):return dict(role=role,content=content)
    order=[0,1]*6
    random.Random(648).shuffle(order)
    with Path(path).open("x",encoding="utf8") as out, Client() as client:
        for i,q in enumerate(questions()):
            h=[msg("system",SYSTEM),msg("user",q+" "+FORMAT)]
            draft=ask(h,0)
            h.append(msg("assistant",draft["text"]))
            arms={}
            for a in (["manual","doctor"] if order[i] else ["doctor","manual"]):
                history=h+[msg("user",instruction(a))]
                audit=ask(history,1)
                tool=execute(client,audit["text"]) if a=="doctor" else {"status":"disabled"}
                response=""
                if tool["status"] in ("ok","error","invalid"):
                    response="Tool response: "+tool.get("result","Invalid call.")+"\n"
                final=ask(history+[msg("assistant",audit["text"]),msg("user",response+FINAL)],2)
                arms[a]=dict(audit=audit,tool=tool,final=final)
            out.write(json.dumps(dict(i=i,question=q,draft=draft,arms=arms))+"\n")
            out.flush()
            print("completed",i+1,flush=True)
