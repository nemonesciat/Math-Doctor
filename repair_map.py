"""Small deterministic policies. The caller must supply a trusted target."""
def orbit(table,x):
    path=[]
    while x not in path:
        path.append(x)
        x=table[x]
    return path,frozenset(path[path.index(x):])

def diagnose(table,target):
    n=len(table)
    if not 1<=n<=256 or any(type(x)!=int or not 0<=x<n for x in [*table,target]):
        raise ValueError("Use 1..256 integer states numbered from zero")
    ends=[orbit(table,i)[1] for i in range(n)]
    bad=sorted((sorted(c) for c in set(ends) if target not in c))
    edits=[c[0] for c in bad]
    if table[target]!=target:edits.append(target)
    patched=list(table)
    for i in edits:patched[i]=target
    return dict(basin=sum(c=={target} for c in ends),fixed=table[target]==target,
        cycles=sorted(sorted(c) for c in set(ends)),wrong_cycles=bad,
        edits=sorted(edits),patched=patched)
