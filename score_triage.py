"""Pilot D. Replay evidence via MCP and score without exposing any key to the agent."""
import json, math, sys
from collections import Counter
from contextlib import nullcontext
from pathlib import Path
from triage import tasks, ARMS, CAPS
from certify_triage import KEYS
from chat_adapter import normalize
from conversation import Client, execute
from score_chat import canonical, FAMILIES, answer, transitions
from review import same_task, value_of

def analyze(path,verify=False,extra=None):
    rows=[json.loads(s) for s in Path(path).read_text(encoding="utf8").splitlines()]
    assert len(rows)==len(KEYS)==18
    assert set(Counter(tuple(r["arms"]) for r in rows).values())=={3}
    arms=ARMS
    if extra:
        extra_rows=list(map(json.loads,Path(extra).read_text(encoding="utf8").splitlines()))
        for r,e in zip(rows,extra_rows,strict=True):
            assert e.pop("i")==r["i"]
            r["arms"]["examples"]=e
        arms=(*arms,"examples")
    stats={a:Counter() for a in arms}
    pred={a:[] for a in ["draft",*arms,*[a+"_gate" for a in arms if a!="hand"]]}
    cases=[]
    with Client() if verify else nullcontext() as client:
        for i,(q,key,r) in enumerate(zip(tasks(),KEYS,rows,strict=True)):
            assert i==r["i"] and q==r["question"] and set(r["arms"])==set(arms)
            fam=FAMILIES[i%3]
            name,orig=canonical(q)
            if verify:
                control=execute(client,"CALL "+name+" "+json.dumps(orig))
                assert value_of(fam,json.loads(control["result"]))==key
            draft=answer(r["draft"])
            pred["draft"].append(draft==key)
            case=[i,fam,key,draft]
            for a in arms:
                branch=r["arms"][a]
                budget=stats[a]
                for turn,limit in zip((r["draft"],branch["audit"],branch["final"]),CAPS):
                    assert turn["prompt"]+limit<=1536 and 0<=turn["completion"]<=limit
                    budget.update(prompt=turn["prompt"],generated=turn["completion"],
                                  cut=int(turn["stop"]=="length"))
                final=answer(branch["final"])
                budget["parse_failures"]+=int(final is None)
                pred[a].append(final==key)
                # Exploratory sensitivity only. Never change the registered score.
                budget["fallback_score"]+=int((draft if final is None else final)==key)
                budget["explicit_wrong_replacements"]+=int(draft==key and final is not None and final!=key)
                tool=branch["tool"]
                budget[tool["status"]]+=1
                budget["tool_sec"]+=tool.get("seconds",0)
                case.append(final)
                if a=="hand":
                    assert tool["status"]=="disabled"
                    continue
                if verify:
                    raw=branch["audit"]["text"]
                    check=execute(client,normalize(raw) or raw)
                    assert all(check.get(k)==tool.get(k) for k in ["name","args","status","result"])
                matched=tool["status"]=="ok" and same_task(fam,orig,tool["name"],tool["args"])
                accepted=False
                if matched:
                    target=value_of(fam,json.loads(tool["result"]))
                    assert target==key
                    accepted=target==final
                    budget["check_correct" if draft==key else "check_wrong"]+=1
                    budget["followed"]+=int(accepted)
                    budget[fam+"_checks"]+=1
                pred[a+"_gate"].append((final if accepted else draft)==key)
                case.append("matched" if matched else tool["status"])
            cases.append(case)
    n=len(rows)
    bad=n-sum(pred["draft"])
    for a in arms[1:]:
        b=stats[a]
        draws=b["check_correct"]+b["check_wrong"]
        b["expected_wrong_random"]=draws*bad/n
        b["upper_tail_random"]=sum(math.comb(bad,j)*math.comb(n-bad,draws-j)
            for j in range(b["check_wrong"],min(draws,bad)+1))/math.comb(n,draws)
    return dict(scores={a:sum(v) for a,v in pred.items()},
        families={f:{a:sum(v[i::3]) for a,v in pred.items()} for i,f in enumerate(FAMILIES)},
        changes={a:transitions(pred["draft"],v) for a,v in pred.items() if a!="draft"},
        free_to_coached=transitions(pred["free"],pred["coached"]),
        costs=stats,cases=cases,encoded_baseline=n if verify else None)

if __name__=="__main__":
    result=analyze(Path(__file__).with_name("triage.jsonl"),"--verify" in sys.argv,
                   Path(__file__).with_name("examples.jsonl") if "--examples" in sys.argv else None)
    print(json.dumps(result,indent=2))
