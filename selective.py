"""Pilot E. No answer keys, tool responses or training in this sampler."""
import json, random, time

MATRICES=[
 [[11,4],[3,2]], [[47,31],[32,21]], [[8,-6],[4,-3]],
 [[-9,5],[7,8]], [[23,12],[33,17]], [[18,13],[19,14]]]
SMITH=[
 [[3,0],[0,12]], [[6,9],[12,3]], [[21,14],[7,35]],
 [[8,12],[4,20]], [[5,10],[15,25]], [[18,24],[6,18]]]
CLAIMS=["2*x+1 >= 18","x % 5 != 2 or x > 18","(x-4)*(x-16) >= 0",
        "3*x-7 > 32","x*x >= 290","x >= 4 or x == 2"]
WIDE=[
 [[1,2,3],[2,4,6]],[[1,0,2],[0,1,3]],
 [[0,0,0,0],[2,4,1,7]], [[1,1,1],[1,1,2],[2,2,3]],
 [[1,0,1],[0,1,1],[1,1,3]], [[2,4,6,8],[1,2,3,4],[3,6,9,12]]]
def tasks():
    for d,s,c,w in zip(MATRICES,SMITH,CLAIMS,WIDE,strict=True):
        yield "det",dict(matrix=d),f"Find the signed determinant of {d}."
        yield "smith",dict(matrix=s),f"Find the largest positive Smith invariant factor over Z of {s}."
        yield "threshold",dict(claim=c,lower=0,upper=23),f"Find the smallest integer k in 0..23 such that {c} holds for every integer x from k through 23 inclusive. % is remainder."
        yield "nullity",dict(matrix=w),f"Find the dimension over Q of the right kernel of {w}."
CAPS=(16,16,8)
def run(req,path,constrained=False):
    def ask(msg,j,seed):
        start=time.monotonic()
        fmt={}
        if constrained:
            fmt["grammar"]='root ::= ("KEEP" | "CHECK")' if j==2 else 'root ::= "-"? [0-9]{1,8}'
        d=req("v1/chat/completions",dict(model="local",messages=msg,temperature=0.55,**fmt,
             seed=seed,max_tokens=CAPS[j],chat_template_kwargs={"enable_thinking":False},stream=False))
        c=d["choices"][0]
        u=d["usage"]
        assert u["completion_tokens"]<=CAPS[j] and u["prompt_tokens"]+CAPS[j]<=1536
        return dict(text=c["message"].get("content") or "",stop=c["finish_reason"],
            prompt=u["prompt_tokens"],completion=u["completion_tokens"],seconds=time.monotonic()-start)
    def msg(role,text):return dict(role=role,content=text)
    order=list(range(24))
    random.Random(148).shuffle(order)
    questions=list(tasks())
    with open(path,"x",encoding="utf8") as out:
        for i in order:
            q=questions[i][2]
            h=[msg("user",q+" Return only one integer, without explanation.")]
            a,b=[ask(h,j,14000+2*i+j) for j in range(2)]
            options="KEEP or CHECK" if (i//4+i)%2 else "CHECK or KEEP"
            t=ask(h+[msg("assistant",a["text"]),msg("user","Verification is scarce. Choose CHECK if you suspect your answer is wrong, KEEP if confident. Reply with one word only: "+options+".")],2,16000+i)
            out.write(json.dumps(dict(i=i,q=q,a=a,b=b,t=t))+"\n")
            out.flush()
            print(i,flush=True)
