"""Independent answer keys and concrete certificates, kept out of the runner."""
from pathlib import Path
from triage import tasks
from score_chat import canonical
from certify_chat import PRELUDE, witness
from verify import check_source, theorem

KEYS=[10,8,7,2,49,14,0,9,6,-15,42,19,42,4,13,13,318,19]

def generate():
    src=[PRELUDE.replace("ChatChecks","TriageChecks")]
    for i,(q,k) in enumerate(zip(tasks(),KEYS,strict=True)):
        _,args=canonical(q)
        if "matrix" in args:
            m=tuple(sum(args["matrix"],[]))
            goal=f"det {m} = {k}" if i%3==0 else witness(m,k)
            src.append(f"theorem matrix{i} : {goal} := by decide\n#print axioms matrix{i}\n")
        else:
            claim=args["claim"]
            src.extend([theorem(claim,k,23,i*2),theorem("not ("+claim+")",k-1,k-1,i*2+1)])
    return "\n".join(src)+"\nend TriageChecks\n"

if __name__=="__main__":
    src=generate()
    checked=check_source(src)
    if not checked["checked"] or checked["log"].count("does not depend on any axioms")!=24:
        raise SystemExit(checked["log"])
    Path(__file__).with_name("TriageChecks.lean").write_text(src,encoding="utf8")
    print("24 checks for 18 answers passed.")
