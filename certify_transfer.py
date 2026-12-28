"""Check concrete determinants, diagonalizations and rank minors in Lean."""
from pathlib import Path
from itertools import combinations, permutations
from certify_chat import PRELUDE,witness
from score_transfer import reference
from transfer import tasks
from verify import check_source

def minor(m,rows,cols):
    terms=[]
    for p in permutations(cols):
        sign="-" if sum(i>j for i,j in combinations(p,2))%2 else "+"
        terms.append(sign+" "+"*".join(str(m[i][j]) for i,j in zip(rows,p)))
    return "((0 : Int) "+" ".join(terms)+")"

def rank_check(m,n):
    rank=len(m[0])-n
    def test(k,op,sep):
        expr=[minor(m,r,c)+op+"0" for r in combinations(range(len(m)),k)
              for c in combinations(range(len(m[0])),k)]
        return "("+sep.join(expr)+")" if expr else "True"
    return test(rank," ≠ "," ∨ ")+" ∧ "+test(rank+1," = "," ∧ ")+f" ∧ {len(m[0])} - {rank} = {n}"

def generate():
    src=[PRELUDE.replace("ChatChecks","TransferChecks")]
    for i,(kind,m,_) in enumerate(tasks()):
        k=reference(kind,m)
        a=tuple(sum(m,[]))
        if kind=="det":goal=f"det {a} = {k}"
        elif kind=="null":goal=rank_check(m,k)
        else:
            s=reference("smith",m)
            goal=witness(a,s)
            if kind=="sum":
                wide=[row+[0] for row in m]
                goal+=" ∧ "+rank_check(wide,k-s)+f" ∧ {s} + {k-s} = {k}"
        src.append(f"theorem item{i} : {goal} := by decide\n#print axioms item{i}\n")
    return "\n".join(src)+"\nend TransferChecks\n"

if __name__=="__main__":
    src=generate()
    check=check_source(src)
    if not check["checked"] or check["log"].count("does not depend on any axioms")!=24:
        raise SystemExit(check["log"])
    Path(__file__).with_name("TransferChecks.lean").write_text(src,encoding="utf8")
    print("24 transfer certificates passed.")
