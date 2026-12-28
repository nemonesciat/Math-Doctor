"""Generate Lean only from parsed integer terms. No user-supplied tactics or imports."""
import ast
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from exact import parse, require

OPS = {ast.Add:"+",ast.Sub:"-",ast.Mult:"*",ast.Mod:"%",ast.Eq:"=",
       ast.NotEq:"≠",ast.Gt:">",ast.Lt:"<",ast.GtE:"≥",ast.LtE:"≤"}

def term(t):
    if isinstance(t,ast.Name):
        require(t.id=="x")
        return "x"
    if isinstance(t,ast.Constant):
        return f"({t.value} : Int)"
    if isinstance(t,ast.UnaryOp):
        require(isinstance(t.op,(ast.USub,ast.Not)))
        return "("+("¬ " if isinstance(t.op,ast.Not) else "-")+term(t.operand)+")"
    if isinstance(t,ast.BoolOp):
        return "("+(" ∨ " if isinstance(t.op,ast.Or) else " ∧ ").join(map(term,t.values))+")"
    if isinstance(t,ast.Compare):
        require(len(t.ops)==1)
        op, left, right = t.ops[0], t.left, t.comparators[0]
    else:
        require(isinstance(t,ast.BinOp))
        op, left, right = t.op, t.left, t.right
        if isinstance(op,ast.Mod):
            require(isinstance(right,ast.Constant) and right.value>0,"Use positive literal modulus")
    require(type(op) in OPS,"Unsupported Lean operator")
    return f"({term(left)} {OPS[type(op)]} {term(right)})"

def proposition(claim):
    names=set()
    t=parse(claim,names,True)
    require(names=={"x"})
    return term(t)

def theorem(claim, cutoff, upper=None, index=0):
    require(type(index) is int and index>=0)
    require(type(cutoff) is int and abs(cutoff)<=100000)
    expr=proposition(claim)
    if upper is None:
        goal=f"∀ x : Int, x ≥ ({cutoff}) → {expr}"
        proof="intro x hx; omega"
    else:
        require(type(upper) is int and 0<=upper-cutoff<=63,"Use 1..64 integers")
        goal=f"∀ i : Fin {upper-cutoff+1}, let x : Int := (i.val : Int) + ({cutoff}); {expr}"
        proof="decide"
    return f"theorem checked{index} : {goal} := by {proof}\n#print axioms checked{index}\n"

def check_source(source):
    lean=shutil.which("lean")
    require(lean,"Lean required on PATH")
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/"Witness.lean"
        p.write_text(source,encoding="utf8")
        env={k:v for k,v in os.environ.items() if k.upper() not in ("LEAN_PATH","LEAN_SRC_PATH")}
        proc=subprocess.run([lean,p.name],cwd=tmp,env=env,timeout=15,
              capture_output=True,encoding="utf8",errors="replace",
              creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
    log=proc.stdout+proc.stderr
    checked=proc.returncode==0 and "sorryAx" not in log and "warning:" not in log
    return dict(checked=checked,log=log[:3500])

def lean_check(claim,cutoff,upper=None):
    src=theorem(claim,cutoff,upper)
    return dict(source=src,scope="All integers from cutoff" if upper is None else
                "Inclusive finite interval only",**check_source(src))
