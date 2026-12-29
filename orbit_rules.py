"""Compile known response laws into answer-free repair policies."""
from collections import Counter

# degree under scalar multiplication, sign under a column swap
LAWS = ((2,-1),(2,1),(1,1),(2,1))

def compile_law(degree, sign):
    if type(degree) is not int or degree<0 or sign not in (-1,1):
        raise ValueError("Expected nonnegative degree and sign")
    return 1, sign, pow(2, -degree, 7)

def vote(values):
    return Counter(values).most_common(1)[0][0]

def policies(k, rows):
    if len(rows)!=4 or any(len(row)!=3 or any(type(t)!=int or not 0<=t<7 for t in row) for row in rows):
        raise ValueError("Expected four triples of residues")
    inv=compile_law(*LAWS[k])
    decoded=[[x*c%7 for x,c in zip(row,inv)] for row in rows]
    a,b,c=decoded[0]
    candidates=[r[0] for r in rows[1:]]
    return dict(base=a,raw=vote(sum(rows,[])),majority=vote(decoded[0]),
                pool=vote(sum(decoded,[])),two=b if b in candidates else a,
                gated=b if b==c and b in candidates else a,
                contrast=vote(decoded[1]),r917=vote(decoded[2]),r918=vote(decoded[3]))
