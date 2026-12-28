"""Declared proof routes and finite guard search."""
from itertools import combinations
from math import prod
from exact import counterexample, require

def guards(claim, domains, candidates):
    require(isinstance(candidates,list) and 1 <= len(candidates)<=6
            and all(type(c) is str for c in candidates) and len(set(candidates))==len(candidates))
    require(type(domains) is dict and prod(hi-lo+1 for lo,hi in domains.values())<=750)
    # The claim itself must mention every variable so that every subset has the same domain.
    good, rejected = [], []
    for k in range(len(candidates)+1):
        for subset in combinations(candidates,k):
            if any(set(g["requires"]).issubset(subset) for g in good):
                continue
            r=counterexample(claim,domains,list(subset))
            if r["tested"] and not r["undefined"] and "witness" not in r:
                good.append(dict(requires=subset,covered=r["tested"]))
            elif len(rejected)<8:
                rejected.append(dict(requires=subset,witness=r.get("witness"),
                    undefined=r.get("first_undefined"),status=r["status"]))
    return dict(minimal_sets=good,rejections_sample=rejected,
        scope="Inclusion-minimal subsets within supplied candidates and integer box only. Excludes vacuous or undefined checks.")

def trace(steps, goal):
    require(type(steps) is list and 1<=len(steps)<=64)
    nodes={}
    for s in steps:
        require(type(s) is dict and set(s)=={"id","status","routes"})
        i=s["id"]
        require(type(i) is str and 0<len(i)<=48 and i not in nodes)
        require(s["status"] in ("supported","open","refuted","derived"))
        routes=s["routes"]
        require(type(routes) is list and len(routes)<=8 and
                bool(routes)==(s["status"]=="derived"))
        require(all(type(r) is list and 0<len(r)<=16 and all(type(x) is str for x in r) for r in routes))
        nodes[i]=s
    visiting=set()
    results={}
    def visit(i):
        require(i in nodes and i not in visiting,"Unknown premise or circular proof")
        if i in results:
            return results[i]
        visiting.add(i)
        s=nodes[i]
        status=s["status"]
        if status=="derived":
            paths=[[visit(j) for j in r] for r in s["routes"]]
            if any(all(x=="supported" for x in r) for r in paths):
                status="supported"
            elif all(any(x in ("blocked","refuted") for x in r) for r in paths):
                status="blocked"
            else:
                status="open"
        visiting.remove(i)
        results[i]=status
        return status
    for i in nodes:
        visit(i)
    return dict(goal=goal,status=visit(goal),steps=results,
        scope="Self-reported premises. A blocked proof need not have a false conclusion.")
