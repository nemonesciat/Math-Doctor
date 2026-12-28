"""Check integer proposals against the host's original structured task."""
import json
if __name__=="__main__":
    import sys
    from pathlib import Path
    sys.path.insert(0,str(Path(__file__).resolve().parent))
from exact import require, rank
from diagnose import threshold

def same_task(quantity,original,name,args):
    expected={"det":"math_rank","smith":"math_rank","threshold":"math_threshold"}
    def wire(obj):
        return json.dumps(obj,sort_keys=True,allow_nan=False)
    return (quantity in expected and name==expected[quantity]
            and isinstance(original,dict) and wire(original)==wire(args))

def value_of(quantity, data):
    if quantity=="det":
        require("determinant" in data, "Expected a square matrix")
        value=data["determinant"]
        require("/" not in value,"Only integer answers are supported")
        return int(value)
    if quantity=="smith":
        factors=data.get("smith_nonzero_Z")
        require(bool(factors),"Expected a nonzero integer matrix")
        return int(factors[-1])
    require(quantity=="threshold","Unknown quantity")
    value=data["minimum_nonempty_cutoff"]
    require(type(value) is int,"No nonempty cutoff exists")
    return value

def review(quantity, original, draft, proposal, tool, arguments):
    """Recompute; never accept a claimed result or a changed problem as evidence."""
    require(type(draft) is int and type(proposal) is int,"Use integer answers")
    if not same_task(quantity,original,tool,arguments):
        return dict(selected=draft,status="unmatched",verified=False,
                    reason="Question or operation differs. Draft retained without verification.")
    data=(threshold if quantity=="threshold" else rank)(**original)
    target=value_of(quantity,data)
    selected=proposal if target==proposal else draft
    return dict(selected=selected,verified=selected==target,
                status="accepted" if target==proposal else "retained",
                reference=target,scope="Exact recomputation for the supplied structured task only.")

if __name__=="__main__":
    try:
        name,args=json.load(sys.stdin.buffer)
        require(name=="math_review")
        print(json.dumps(review(**args)))
    except Exception as exc:
        print(json.dumps(str(exc)[:300]))
        sys.exit(1)
