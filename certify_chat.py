"""Independent concrete Lean checks. No model outputs or generated tactics."""
from pathlib import Path
from math import gcd
from score_chat import canonical, KEYS
from conversation import questions
from verify import check_source, theorem

PRELUDE="""-- Matrices are listed in row-major order.
namespace ChatChecks
abbrev Matrix2 := Int × Int × Int × Int
def det : Matrix2 → Int
  | (a,b,c,d) => a*d-b*c
def mul : Matrix2 → Matrix2 → Matrix2
  | (a,b,c,d), (e,f,g,h) => (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def unitDet (m : Matrix2) : Prop := det m = 1 ∨ det m = -1
instance (m : Matrix2) : Decidable (unitDet m) := by unfold unitDet; infer_instance
"""

def bezout(a,b):
    if b==0:
        return (1 if a>0 else -1),0
    x,y=bezout(b,a%b)
    return y,x-(a//b)*y

def witness(m,k):
    a,b,c,d=m
    g=gcd(*m)
    pairs=sorted(range(-12,13),key=abs)
    u,v=next((u,v) for u in pairs for v in pairs if gcd(u,v)==1 and gcd(u*a+v*c,u*b+v*d)==g)
    s,t=u*a+v*c,u*b+v*d
    p,q=bezout(s,t)
    x,y=bezout(u,v)
    z=((-y*a+x*c)*p+(-y*b+x*d)*q)//g
    sign=1 if a*d>b*c else -1
    left=(u,v,sign*(-y-z*u),sign*(x-z*v))
    right=(p,-t//g,q,s//g)
    return (f"unitDet {left} ∧ unitDet {right} ∧\n  mul (mul {left} {m}) {right} = ({g},0,0,{k}) ∧ "
            f"(0 : Int) < {g} ∧ (0 : Int) < {k} ∧ ({k} : Int) % {g} = 0")

def generate():
    src=[PRELUDE]
    for i,(question,k) in enumerate(zip(questions(),KEYS,strict=True)):
        _,args=canonical(question)
        if i%3==2:
            claim=args["claim"]
            src.extend([theorem(claim,k,23,2*i),theorem("not ("+claim+")",k-1,k-1,2*i+1)])
        else:
            m=tuple(sum(args["matrix"],[]))
            goal=f"det {m} = {k}" if i%3==0 else witness(m,k)
            src.append(f"theorem matrix{i} : {goal} := by decide\n#print axioms matrix{i}\n")
    return "\n".join(src)+"\nend ChatChecks\n"

if __name__=="__main__":
    src=generate()
    checked=check_source(src)
    if not checked["checked"] or checked["log"].count("does not depend on any axioms")!=16:
        raise SystemExit(checked["log"])
    Path(__file__).with_name("ChatChecks.lean").write_text(src,encoding="utf8")
    print("16 checks for 12 answers passed.")
