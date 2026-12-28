"""Lean-check distance certificates and closed subsets for the archived graphs."""
from score_escape import replay,read,Path
from verify import check_source
ROOT=Path(__file__).resolve().parent

def generate(cases):
    lines=["namespace EscapeMaps",
           "def lookup (xs : List Nat) (i : Nat) : Nat := xs[i]?.getD 99"]
    for c in cases:
        i,g,opts=c["i"],c["g"],c["options"]
        best=c["oracle"]
        edits=[s[0] for s in best["traps"]]
        lines.extend([f"def f{i} := lookup {best['policy']}",f"def r{i} := lookup {best['distance']}"])
        terms=[f"f{i} {g} = {g}"]
        for x,row in enumerate(opts):
            if x==g:continue
            terms.append(f"r{i} (f{i} {x}) < r{i} {x}")
            terms.append(f"f{i} {x} ∈ ({[g] if x in edits else row} : List Nat)")
        for trap in best["traps"]:
            terms.append(f"({g} : Nat) ∉ {trap}")
            for x in trap:
                for y in set(opts[x]):terms.append(f"({y} : Nat) ∈ {trap}")
        for j,s in enumerate(best["traps"]):
            for b in best["traps"][:j]:
                terms.extend(f"({x} : Nat) ∉ {b}" for x in s)
        lines.append(f"theorem graph{i} : "+" ∧\n    ".join(terms)+f" := by decide\n#print axioms graph{i}")
    return "\n".join(lines)+"\nend EscapeMaps\n"

def save(rows):
    src=generate(replay(rows)["cases"])
    result=check_source(src)
    lines=result["log"].splitlines()
    if not result["checked"] or any(not any(
        f"'EscapeMaps.graph{i}'" in line and
        ("does not depend on any axioms" in line or "depends on axioms: [propext, Quot.sound]" in line)
        for line in lines) for i in range(16)):
        raise ValueError(result["log"])
    (ROOT/"EscapeMaps.lean").write_text(src,encoding="utf8")
    print("16 transition certificates passed")

if __name__=="__main__":save(read(ROOT/"escape.jsonl"))
