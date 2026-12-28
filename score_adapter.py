"""Paired exploratory analysis with strict final turns replaced only for recovered calls."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from chat_adapter import normalize
from conversation import execute, Client
from score_chat import score, answer, KEYS, canonical

def paired(source, changes):
    rows=list(map(json.loads,Path(source).read_text(encoding="utf8").splitlines()))
    replaced=list(map(json.loads,Path(changes).read_text(encoding="utf8").splitlines()))
    recover={}
    for row in rows:
        branch=row["arms"]["doctor"]
        text=normalize(branch["audit"]["text"])
        if text and branch["tool"]["status"] in {"invalid","skip"}:
            recover[row["i"]]=text
    assert list(recover)==[r["i"] for r in replaced]
    replay=[]
    with Client() as client:
        for r in replaced:
            i=r["i"]
            branch=rows[i]["arms"]["doctor"]
            tool=execute(client,recover[i])
            assert all(tool.get(k)==r["tool"].get(k) for k in ("status","args","name","result"))
            replay.append(dict(i=i,key=KEYS[i],draft=answer(rows[i]["draft"]),
                original=answer(branch["final"]),new=answer(r["final"]),
                correct_call=(tool.get("name"),tool.get("args"))==canonical(rows[i]["question"])))
            branch.update(tool=r["tool"],final=r["final"])
    with TemporaryDirectory() as d:
        p=Path(d)/"paired.jsonl"
        p.write_text("".join(json.dumps(r)+"\n" for r in rows),encoding="utf8")
        return dict(pairs=replay,analysis=score(p),
                    extra_generated=sum(r["final"]["completion"] for r in replaced),
                    extra_prompt=sum(r["final"]["prompt"] for r in replaced))

if __name__=="__main__":
    root=Path(__file__).parent
    print(json.dumps(paired(root/"chat.jsonl",root/"retries.jsonl")))
