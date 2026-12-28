"""Optional, narrow text adapter for two read-only tools in the pilot."""
import json
import re

_HEAD = re.compile(r"^\s*[*`]*CALL[*`]*\s*:?[ \t\n]*[*`]*(math_rank|math_threshold)[*`]*\s*:?\s*",re.I)

def normalize(text):
    """Preserve model-chosen tool and parameters or decline to dispatch."""
    m=_HEAD.match(text)
    if not m or text.upper().count("CALL")!=1:
        return None
    rest=re.sub(r"^with arguments:\s*","",text[m.end():],count=1,flags=re.I)
    fenced=rest.startswith("```")
    if fenced:
        start=re.match(r"^```(?:json)?\s*",rest,re.I)
        rest=rest[start.end():]
    def unique(pairs):
        obj=dict(pairs)
        if len(obj)!=len(pairs):
            raise ValueError("Duplicate field")
        return obj
    try:
        args,end=json.JSONDecoder(object_pairs_hook=unique).raw_decode(rest)
    except (ValueError,RecursionError):
        return None
    if type(args)!=dict:
        return None
    tail=rest[end:].strip()
    if fenced:
        if not tail.startswith("```"):
            return None
        tail=tail[3:].strip()
    if tail and not re.match(r"^\**(?:reason|explanation)\b",tail,re.I):
        return None
    if "{" in tail or "}" in tail:
        return None
    return "CALL "+m[1].lower()+" "+json.dumps(args)
