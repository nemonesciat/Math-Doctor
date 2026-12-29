"""Induce a diagnostic from arithmetic coincidences, then check a typed composition."""
import json
from basins import M,order,ALPH
from score_basins import ROOT
from score_transfer import OPS,reference,evaluate,Client,execute
from score_selective import integer,read,tasks
from certify_transfer import rank_check,witness,PRELUDE,check_source

def extract():
    rows=sorted(read(ROOT/"constrained.jsonl"),key=lambda r:r["i"])
    found=[]
    for i,((k,args,q),r) in enumerate(zip(tasks(),rows,strict=True)):
        assert q==r["q"] and i==r["i"]
        if k not in ("smith","nullity"):continue
        m=args["matrix"]
        target="null" if k=="nullity" else k
        correct=reference(target,m)
        a=integer(r["a"]["text"])
        if a==correct:continue
        alternatives={"rank":len(m[0])-reference("null",m),
                      "left nullity":len(m)-len(m[0])+reference("null",m)}
        if len(m)==len(m[0])==2:
            alternatives["abs(det)"]=abs(reference("det",m))
        for label,value in alternatives.items():
            if a==value:found.append((i,target,label,a,correct))
    return found

def run(matrices=M,namespace="BasinChecks"):
    matches=extract()
    # Enable only prewritten operations. Never execute text from the agent.
    enabled={"det"}|{x[1] for x in matches}
    if {"null","smith"}<=enabled:enabled.add("sum")
    src=[PRELUDE.replace("ChatChecks",namespace)]
    with Client() as c:
        for i,m in enumerate(matrices):
            op=("smith","null","sum","det")[i%4]
            assert op in enabled
            r=execute(c,"CALL math_rank "+json.dumps({"matrix":m}))
            assert r["status"]=="ok"
            y=evaluate(op,m,json.loads(r["result"]))
            assert y==reference(op,m)
            if op=="null":goal=rank_check(m,y)
            elif op=="det":goal=f"det {tuple(sum(m,[]))} = {y}"
            else:
                s=reference("smith",m)
                goal=witness(tuple(sum(m,[])),s)
                if op=="sum":
                    goal+=" ∧ "+rank_check([row+[0] for row in m],y-s)+f" ∧ {s} + {y-s} = {y}"
            src.append(f"theorem item{i} : {goal} := by decide\n#print axioms item{i}\n")
    src="\n".join(src)+"\nend "+namespace+"\n"
    result=check_source(src)
    if not result["checked"] or result["log"].count("does not depend on any axioms")!=16:
        raise ValueError(result["log"])
    (ROOT/(namespace+".lean")).write_text(src,encoding="utf8")
    print(matches, sorted(enabled), "16 checks passed")
if __name__=="__main__":
    import sys
    if "--signature" in sys.argv:
        from signature_trial import M as fresh, matrix
        run(fresh,"SignatureBase")
        run([matrix(i,3) for i in range(16)],"SignatureChanged")
    elif "--escape" in sys.argv:
        from escape import M as fresh
        run(fresh,"EscapeChecks")
    else:run()
