"""Generate both sufficiency and boundary refutations, then ask Lean to check the batch."""
from pathlib import Path
from benchmark import tasks
from verify import check_source, theorem

def generate():
    src=[]
    for i,t in enumerate(tasks()):
        k=t["options"][t["key"]]
        assert 0<k<=16 and len(set(t["options"]))==4
        src.append(theorem(t["claim"],k,16,2*i))
        src.append(theorem("not ("+t["claim"]+")",k-1,k-1,2*i+1))
    return "\n".join(src)

if __name__=="__main__":
    src=generate()
    out=check_source(src)
    if not out["checked"] or out["log"].count("does not depend on any axioms")!=48:
        raise SystemExit(out["log"])
    Path(__file__).with_name("Pilot.lean").write_text(src,encoding="utf8")
    print("24 upper intervals and 24 failures immediately below the minimum checked.")
