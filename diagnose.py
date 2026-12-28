"""Exact finite-domain guard diagnostics using the restricted predicate parser."""
from fractions import Fraction
from exact import parse, calc, require

def threshold(claim, lower, upper):
    require(type(lower) is int and type(upper) is int and
            -1000000 <= lower <= upper <= 1000000 and upper-lower < 5000,
            "Give a nonempty interval of at most 5000 integers")
    names = set()
    tree = parse(claim, names, True)
    require(names == {"x"}, "Use precisely one variable x")
    last, undefined, failed = None, 0, 0
    for x in range(lower, upper+1):
        try:
            if calc(tree, {"x": Fraction(x)}):
                continue
            failed += 1
            last = (x, "false")
        except ZeroDivisionError:
            last = (x, "undefined")
            undefined += 1
    return dict(domain=[lower,upper], failed=failed, undefined=undefined,
                largest_bad=last, minimum_nonempty_cutoff=lower if last is None else
                last[0]+1 if last[0]<upper else None,
                scope="x >= cutoff on this interval only. Undefined evaluations are rejected.")
