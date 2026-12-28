"""Host-bound verification. The policy sees responses only. No model needed for replay."""
import json, math, random, re, sys
from pathlib import Path
from itertools import combinations, permutations
from selective import tasks, CAPS
from conversation import Client, execute
from review import value_of
ROOT=Path(__file__).resolve().parent

def integer(s):
    s=s.strip().strip("*").strip()
    return int(s) if re.fullmatch(r"[+-]?[0-9]+",s) else None

def orders(a,b,v):
    ids=list(range(len(a)))
    random.Random(211).shuffle(ids)
    def diff(i):return a[i] is None or b[i] is None or a[i]!=b[i]
    return dict(random=ids,
        choice=sorted(ids,key=lambda i:{"CHECK":0,"KEEP":2}.get(v[i],1)),
        disagreement=sorted(ids,key=diff,reverse=True),
        combined=sorted(ids,key=lambda i:int(v[i]=="CHECK")+diff(i),reverse=True))

def independent(kind,args):
    # Separate direct arithmetic. No SymPy or execution of supplied formulas.
    if kind=="threshold":
        def valid(x):
            return {"2*x+1 >= 18":2*x+1>=18,"x % 5 != 2 or x > 18":x%5!=2 or x>18,
              "(x-4)*(x-16) >= 0":(x-4)*(x-16)>=0,"3*x-7 > 32":3*x-7>32,
              "x*x >= 290":x*x>=290,"x >= 4 or x == 2":x>=4 or x==2}[args["claim"]]
        return 1+max((x for x in range(24) if not valid(x)),default=-1)
    m=args["matrix"]
    def minor(rows,cols):
        return sum((-1)**sum(x>y for x,y in combinations(p,2))*
                   math.prod(m[r][c] for r,c in zip(rows,p)) for p in permutations(cols))
    if kind=="nullity":
        n=len(m[0])
        for k in range(min(len(m),n),-1,-1):
            if any(minor(r,c) for r in combinations(range(len(m)),k)
                   for c in combinations(range(n),k)):return n-k
    d=minor(range(2),range(2))
    if kind=="det":return d
    assert kind=="smith" and d
    return abs(d)//math.gcd(*sum(m,[]))

def collect(path):
    with Client() as client,path.open("x",encoding="utf8") as out:
        for kind,args,_ in tasks():
            name="math_threshold" if kind=="threshold" else "math_rank"
            record=execute(client,"CALL "+name+" "+json.dumps(args))
            assert record["status"]=="ok",record
            out.write(json.dumps(record)+"\n")

def read(path):
    return [json.loads(s) for s in path.read_text(encoding="utf8").splitlines()]

def score(rows,checks):
    rows=sorted(rows,key=lambda r:r["i"])
    qs=list(tasks())
    assert len(rows)==len(checks)==len(qs)==24
    a,b=([integer(r[k]["text"]) for r in rows] for k in ["a","b"])
    v=[r["t"]["text"].strip().upper() for r in rows]
    policies=orders(a,b,v)
    key=[]; values=[]; kinds=[]
    for i,((kind,args,q),r,t) in enumerate(zip(qs,rows,checks)):
        assert r["i"]==i and q==r["q"]
        for k,cap in zip("abt",CAPS):
            assert 0<=r[k]["completion"]<=cap and r[k]["prompt"]+cap<=1536
        assert t["status"]=="ok" and args==t["args"]
        assert t["name"]==("math_threshold" if kind=="threshold" else "math_rank")
        data=json.loads(t["result"])
        value=len(args["matrix"][0])-data["rank_Q"] if kind=="nullity" else value_of(kind,data)
        key.append(independent(kind,args))
        values.append(value)
        kinds.append(kind)
    assert key==values
    def metrics(x):
        return dict(correct=sum(j==k for j,k in zip(x,key)),
          gains=sum(i!=k==j for i,j,k in zip(a,x,key)),
          losses=sum(i==k!=j for i,j,k in zip(a,x,key)),
          families=[sum(j==k for j,k in zip(x[t::4],key[t::4])) for t in range(4)])
    output=dict(first=metrics(a),second=metrics(b),all_tools=metrics(values),
        missing=[x.count(None) for x in (a,b)],
        signals={s:[len(ix),sum(a[i]!=key[i] for i in ix)] for s,ix in
          {"check":[i for i in range(24) if v[i]=="CHECK"],"keep":[i for i in range(24) if v[i]=="KEEP"],
           "different":[i for i in range(24) if a[i]!=b[i] or a[i] is None or b[i] is None]}.items()},
        costs={k:sum(r[j][k] for r in rows for j in "abt") for k in ("prompt","completion","seconds")})
    for name,order in policies.items():
        assert sorted(order)==list(range(24))
        x=a.copy()
        path=[metrics(x)["correct"]]
        output[name]={}
        for h,i in enumerate(order[:8],1):
            x[i]=values[i]
            path.append(metrics(x)["correct"])
            assert path[-1]>=path[-2]
            if h in (4,8):
                output[name][h]=dict(**metrics(x),order=order[:h],trajectory=path.copy(),
                     tool_seconds=sum(checks[j]["seconds"] for j in order[:h]))
    return output

if __name__=="__main__":
    path=ROOT/"bound.jsonl"
    if "--collect" in sys.argv:collect(path)
    if "--verify" in sys.argv:
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            new=Path(tmp)/"replay"
            collect(new)
            for r,s in zip(read(new),read(path),strict=True):
                assert all(r[k]==s[k] for k in ("args","name","status","result"))
    sample="constrained.jsonl" if "--constrained" in sys.argv else "selective.jsonl"
    print(json.dumps(score(read(ROOT/sample),read(path)),indent=2))
