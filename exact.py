"""Isolated exact arithmetic worker. Input strings are never executed."""
import ast, itertools, json, math, operator, re, sys
from pathlib import Path
from fractions import Fraction as F

ops={ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv,ast.Mod:operator.mod,
     ast.Eq:operator.eq,ast.NotEq:operator.ne,ast.Gt:operator.gt,ast.Lt:operator.lt,ast.GtE:operator.ge,ast.LtE:operator.le}

def require(cond,msg='Unsupported syntax or arithmetic limit exceeded'):
    if not cond: raise ValueError(msg)

def parse(text,names,predicate=False,allow_mod=False):
    require(isinstance(text,str) and 0<len(text)<=400 and text.isascii() and '#' not in text)
    root=ast.parse(text.replace('^','**').strip(),mode='eval').body
    require(sum(1 for _ in ast.walk(root))<=100)
    def visit(t,boolean=False):
        if boolean:
            if isinstance(t,ast.BoolOp):
                for a in t.values: visit(a,True)
            elif isinstance(t,ast.UnaryOp) and isinstance(t.op,ast.Not):visit(t.operand,True)
            else:
                require(isinstance(t,ast.Compare) and all(type(o) in ops for o in t.ops),'Use comparisons such as x == y')
                for a in [t.left,*t.comparators]:visit(a)
            return
        if isinstance(t,ast.Name):
            require(re.fullmatch('[A-Za-z][A-Za-z0-9_]{0,23}',t.id))
            names.add(t.id)
            return 1
        if isinstance(t,ast.Constant):
            require(type(t.value) is int and abs(t.value)<=10**12,'Use small integers or fractions')
            return 1
        if isinstance(t,ast.UnaryOp) and isinstance(t.op,(ast.UAdd,ast.USub)):return visit(t.operand)
        require(isinstance(t,ast.BinOp))
        a=visit(t.left)
        if isinstance(t.op,ast.Pow):
            require(isinstance(t.right,ast.Constant) and type(t.right.value) is int and 0<=t.right.value<=16)
            weight=a*max(1,t.right.value)
        else:
            require(type(t.op) in ops and (predicate or allow_mod or not isinstance(t.op,ast.Mod)))
            weight=a+visit(t.right)
        require(weight<=64)
        return weight
    visit(root,predicate)
    return root

def calc(t,env,num=F,guards=None,trace=None):
    def sub(node):return calc(node,env,num,guards,trace)
    if isinstance(t,ast.Name):return env[t.id]
    if isinstance(t,ast.Constant):return num(t.value)
    if isinstance(t,ast.UnaryOp):
        x=sub(t.operand)
        if isinstance(t.op,ast.Not):return not x
        return -x if isinstance(t.op,ast.USub) else x
    if isinstance(t,ast.BoolOp):
        return (all if isinstance(t.op,ast.And) else any)(sub(a) for a in t.values)
    if isinstance(t,ast.Compare):
        x=sub(t.left)
        for op,node in zip(t.ops,t.comparators):
            y=sub(node)
            ok=ops[type(op)](x,y)
            if trace is not None:trace.append([str(x),type(op).__name__,str(y),ok])
            if not ok:return False
            x=y
        return True
    x=sub(t.left)
    if isinstance(t.op,ast.Pow):return x**t.right.value
    y=sub(t.right)
    if isinstance(t.op,(ast.Div,ast.Mod)):
        if guards is not None:guards.append(ast.unparse(t.right)+' != 0')
        if y==0:raise ZeroDivisionError('Zero denominator')
    return ops[type(t.op)](x,y)

def counterexample(claim,domains,assumptions=None):
    if assumptions is None:assumptions=[]
    require(isinstance(assumptions,list) and len(assumptions)<=8)
    require(isinstance(domains,dict) and 1<=len(domains)<=8)
    names=set()
    test=parse(claim,names,True)
    pre=[parse(a,names,True) for a in assumptions]
    require(names==set(domains),'Provide exactly these variable ranges: '+str(sorted(names)))
    ranges=[]
    for pair in domains.values():
        require(isinstance(pair,list) and len(pair)==2 and all(type(x) is int and abs(x)<=10**6 for x in pair) and pair[0]<=pair[1])
        ranges.append(range(pair[0],pair[1]+1))
    size=math.prod(map(len,ranges))
    require(size<=50000,'Limit 50000 integer tuples')
    stats=dict(total=size,tested=0,excluded=0,undefined=0)
    for xs in itertools.product(*(sorted(r,key=lambda x:(abs(x),x)) for r in ranges)):
        env=dict(zip(domains,map(F,xs)))
        try:
            if not all(calc(a,env) for a in pre):
                stats['excluded']+=1
                continue
            trace=[]
            ok=calc(test,env,trace=trace)
            stats['tested']+=1
            if not ok:return dict(status='counterexample',witness=dict(zip(domains,xs)),comparisons=trace,**stats)
        except ZeroDivisionError:
            stats['undefined']+=1
            stats.setdefault('first_undefined',dict(zip(domains,xs)))
    return dict(status='no witness among defined admissible tuples only' if stats['tested'] else 'no defined admissible tuples',**stats)

def symbolic(action,expression,rhs=None,variable=None):
    import sympy as s
    names=set()
    require((action=='equal')==(rhs is not None),'Supply rhs only for equal')
    trees=[parse(t,names) for t in ([expression,rhs] if rhs is not None else [expression])]
    require(len(names)<=5)
    env={n:s.Symbol(n) for n in sorted(names)}
    guards=[]
    x,*rest=[calc(t,env,s.Integer,guards) for t in trees]
    out={'domain':'rational functions over Q, on original common domain','require':guards}
    if action=='equal':
        diff=s.cancel(x-rest[0])
        out.update(identical=diff==0,difference=str(diff))
    elif action=='diff':
        require(variable in env,'Specify a variable appearing in the expression')
        out['result']=str(s.diff(x,env[variable]))
    else:out['result']=str({'factor':s.factor,'expand':s.expand,'cancel':s.cancel,'simplify':s.cancel}[action](x))
    return out

def rank(matrix):
    import sympy as s
    from sympy.matrices.normalforms import smith_normal_form
    require(isinstance(matrix,list) and 1<=len(matrix)<=12 and isinstance(matrix[0],list) and 1<=len(matrix[0])<=12)
    def entry(x):
        require(type(x) in (str,int) and re.fullmatch(r'-?\d{1,10}(?:/\d{1,10})?',str(x)),'Use integers or strings such as 2/3')
        q=F(x)
        return s.Rational(q.numerator,q.denominator)
    require(all(isinstance(r,list) and len(r)==len(matrix[0]) for r in matrix),'Rows must have equal length')
    m=s.Matrix([[entry(x) for x in r] for r in matrix])
    reduced,p=m.rref()
    out=dict(rank_Q=len(p),pivots_zero_based=p,
             kernel_Q=[list(map(str,v)) for v in m.nullspace()],
             left_kernel_Q=[list(map(str,v)) for v in m.T.nullspace()],
             rref_Q=[list(map(str,r)) for r in reduced.tolist()])
    if m.rows==m.cols:out['determinant']=str(m.det())
    if all(x.is_Integer for x in m):
        out['smith_nonzero_Z']=[str(abs(x)) for x in smith_normal_form(m,domain=s.ZZ).diagonal() if x]
    return out

if __name__=='__main__':
    try:
        name,args=json.load(sys.stdin.buffer)
        if name in ('math_threshold','math_guards','math_trace','math_lean'):
            sys.path.insert(0,str(Path(__file__).resolve().parent))
            from diagnose import threshold
            from reason import guards, trace
            from verify import lean_check
            result={'math_threshold':threshold,'math_guards':guards,'math_trace':trace,'math_lean':lean_check}[name](**args)
        elif name=='math_audit':
            sys.path.insert(0,str(Path(__file__).resolve().parent))
            from audit import audit
            result=audit(counterexample,rank,parse,**args)
        else:
            result={'math_counterexample':counterexample,'math_symbolic':symbolic,'math_rank':rank}[name](**args)
        data=json.dumps(result)
        require(len(data)<=12000,'Result too large. Reduce input size.')
        print(data)
    except Exception as ex:
        print(json.dumps(str(ex)[:300]))
        sys.exit(1)
