"""Post-hoc, prompt-matched control for the program arm."""
from transfer import prompts, RULES, run

def trial(req,path):
    def count(text):
        return len(req("tokenize",dict(content=text,add_special=False))["tokens"])
    def matched(route,data):
        msg=data["messages"][0]
        text=msg["content"]
        assert text.startswith(RULES+" ")
        target=count(text)
        neutral=prompts("", "")[1].split(" Give only")[0].rstrip()
        suffix=text[len(RULES):]
        for n in range(60):
            candidate=neutral+" ."*n+suffix
            if count(candidate)==target:
                msg["content"]=candidate
                break
        else:raise ValueError("could not match prompt")
        return req(route,data)
    run_program(matched,path)

def run_program(req,path):
    run(req,path,program_only=True)
