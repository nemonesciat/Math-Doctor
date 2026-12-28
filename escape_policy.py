"""Finite choice policies. Targets and verdicts must be supplied by a trusted host."""
def plan(options,goal):
    """Minimum extra redirects after protecting goal, assuming arbitrary unit edits.

    options[x] is the list of next states available at x. A host may stop at goal.
    Returns distances and one shortest policy after adding the necessary redirects.
    """
    n=len(options)
    if (not 1<=n<=256 or type(goal)!=int or not 0<=goal<n or
        any(not row or any(type(y)!=int or not 0<=y<n for y in row) for row in options)):
        raise ValueError("Expected nonempty rows of integer states in 0..n-1")
    edges=[set(r) for r in options]
    edges[goal]={goal}
    reach=[r|{i} for i,r in enumerate(edges)]
    for k in range(n):
        for r in reach:
            if k in r:r.update(reach[k])
    traps=[]
    for x,r in enumerate(reach):
        if goal not in r and x==min(r) and all(x in reach[y] for y in r):
            traps.append(sorted(r))
            edges[x].add(goal)
    distance={goal:0}
    policy={goal:goal}
    for step in range(1,n):
        for x in range(n):
            if x in distance:continue
            choices=[y for y in edges[x] if distance.get(y)==step-1]
            if choices:distance[x],policy[x]=step,min(choices)
    assert len(distance)==n
    return dict(reachable=sum(goal in r for r in reach),traps=traps,
        policy=[policy[x] for x in range(n)],distance=[distance[x] for x in range(n)])

def eliminate(n,start,propose,accept):
    """One valid option promised. accept must return an exact Boolean."""
    if type(n)!=int or type(start)!=int or not 1<=n<=256 or not 0<=start<n:
        raise ValueError("Bad size or initial choice")
    remaining=set(range(n))
    x=start
    rejected=[]
    while len(remaining)>1:
        verdict=accept(x)
        if type(verdict) is not bool:raise ValueError("Inconclusive verdict")
        if verdict:return x,rejected,len(rejected)+1
        rejected.append(x)
        remaining.remove(x)
        proposed=propose(x)
        x=next((v for v in proposed if type(v) is int and v in remaining),
               min(remaining,key=lambda z:(z-x)%n))
    return x,rejected,len(rejected)
