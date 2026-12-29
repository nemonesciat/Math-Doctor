"""Identify a promised black-box operation by its response to a transformed input."""
def identify(y,z):
    """Pair is f(M), f(2 M J), J swaps columns. M nonsingular integral 2 by 2.

    Returns None for a contradiction. Matching a law does not prove the promise.
    """
    if type(y)!=int or type(z)!=int:raise TypeError("Expected exact integers")
    if y==z==0:return "null"
    if y!=0 and z==-4*y:return "det"
    if y>=1 and z==2*y:return "smith"
    if y>=2 and z==2*y-1:return "sum"
    return None

def probe(f,m):
    if (len(m)!=2 or any(len(r)!=2 for r in m) or
        any(type(x)!=int for r in m for x in r) or
        m[0][0]*m[1][1]==m[1][0]*m[0][1]):
        raise ValueError("Expected nonsingular integral 2 by 2")
    a=[list(r) for r in m]
    b=[[2*x for x in r[::-1]] for r in m]
    return identify(f(a),f(b))
