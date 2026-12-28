"""Pilot F. Independent frozen sessions. The sampler contains no test answers."""
import json,random,time
MATS=[[[2,0],[0,14]],[[10,5],[5,10]],[[4,8],[12,4]],[[9,3],[6,9]],[[12,6],[6,18]],[[8,16],[4,12]]]
RECT=[[[1,1,0],[0,1,1]],[[1,2,4],[3,6,12]],[[2,0,1,0],[0,1,2,1]],
      [[2,2,2,2],[1,1,1,1]],[[1,2,1],[2,4,2],[0,1,0]],[[1,0,0],[0,2,0],[0,0,2]]]
PAIR=[[[3,0],[0,15]],[[2,6],[4,2]],[[4,2],[2,8]],[[10,5],[5,15]],[[6,3],[9,6]],[[8,4],[4,16]]]
DET=[[[2,3],[5,7]],[[4,6],[2,3]],[[3,5],[4,2]],[[12,11],[9,8]],[[1,2],[3,9]],[[7,3],[2,5]]]
def tasks():
    for s,n,p,d in zip(MATS,RECT,PAIR,DET,strict=True):
        yield "smith",s,f"Largest positive Smith invariant factor over Z of {s}?"
        yield "null",n,f"Dimension of the right kernel over Q of {n}?"
        yield "sum",p,f"Add the largest positive Smith invariant over Z of {p} to the dimension of the right kernel over Q of that same matrix with one extra zero column appended."
        yield "det",d,f"Signed determinant of {d}?"
RULES=("For nonsingular integer 2 by 2 matrices, the largest Smith factor is abs(det) divided by the gcd of ALL entries. "
       "Right kernel dimension is columns minus rational rank. Appending a zero column increases this dimension by one.")
ARMS=("plain","advice","rules","program")
def prompts(q,menu):
    suffix=" Give only the integer."
    return [q+suffix,
        "Identify the exact requested quantity before answering. Check for a familiar but different quantity, wrong signs or arithmetic mistakes. Break a compound task into parts, verify each part carefully, and combine the results. "+q+suffix,
        RULES+" "+q+suffix,
        RULES+" Select one operation for the original matrix. "+menu+" "+q+" Reply only with its letter."]
LABELS=["signed determinant","largest Smith factor","right nullity","largest Smith factor plus right nullity after appending a zero column"]
def menu(i):
    shift=(i//4+i%4)%4
    return [(j+shift)%4 for j in range(4)]
def run(req,path,menu_only=False,program_only=False):
    order=list(range(24))
    random.Random(903).shuffle(order)
    with open(path,"x",encoding="utf8") as out:
        for i in order:
            q=list(tasks())[i][2]
            options=" ".join(c+" = "+LABELS[k]+"." for c,k in zip("ABCD",menu(i)))
            row=dict(i=i,q=q,arms={})
            for j in ([3] if menu_only or program_only else [(i//4+i+h)%4 for h in range(4)]):
                start=time.monotonic()
                gram='root ::= [ABCD]' if j==3 else 'root ::= "-"? [0-9]{1,6}'
                d=req("v1/chat/completions",dict(model="local",temperature=0.55,seed=8000+i,
                    messages=[dict(role="user",content=prompts(q,options)[j].removeprefix(RULES+" ") if menu_only else prompts(q,options)[j])],grammar=gram,
                    chat_template_kwargs={"enable_thinking":False},max_tokens=8,stream=False))
                u=d["usage"]
                assert u["completion_tokens"]<=8 and u["prompt_tokens"]+8<=1536
                row["arms"][ARMS[j]]=dict(text=d["choices"][0]["message"]["content"],
                    prompt=u["prompt_tokens"],completion=u["completion_tokens"],seconds=time.monotonic()-start)
            out.write(json.dumps(row)+"\n")
            out.flush()
            print(i,flush=True)
