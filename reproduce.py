"""Rerun against an isolated local llama.cpp server. No model bundled."""
import argparse
from http.client import HTTPConnection
import json, os
from benchmark import run

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--port",type=int,required=True)
    parser.add_argument("--output",required=True)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--reversal",action="store_true")
    mode.add_argument("--chat",action="store_true")
    mode.add_argument("--retry-format",action="store_true")
    mode.add_argument("--basins",action="store_true")
    mode.add_argument("--escape",type=int,choices=[-1,0,1])
    mode.add_argument("--signature",choices=("plain","contrast","inverse","random"))
    mode.add_argument("--signature-middle",choices=("contrast","inverse","random","self"))
    mode.add_argument("--self-axis",action="store_true")
    mode.add_argument("--signature-geometry",action="store_true")
    mode.add_argument("--signature-axis",action="store_true")
    mode.add_argument("--geometry",action="store_true")
    mode.add_argument("--pulse",type=int,choices=[-1,0,1])
    mode.add_argument("--transfer",action="store_true")
    mode.add_argument("--menu-only",action="store_true")
    mode.add_argument("--length-control",action="store_true")
    mode.add_argument("--selective",action="store_true")
    mode.add_argument("--constrained",action="store_true")
    mode.add_argument("--triage",action="store_true")
    mode.add_argument("--examples",action="store_true")
    args=parser.parse_args()
    def req(route,data):
        conn=HTTPConnection("127.0.0.1",args.port,timeout=120)
        headers={"Content-Type":"application/json"}
        if os.getenv("LLAMA_API_KEY"):
            headers["Authorization"]="Bearer "+os.environ["LLAMA_API_KEY"]
        try:
            conn.request("POST","/"+route,body=json.dumps(data),headers=headers)
            reply=conn.getresponse()
            if reply.status!=200:
                raise RuntimeError(f"Local inference failed: {reply.status}")
            return json.loads(reply.read())
        finally:
            conn.close()
    if args.signature_middle:
        import signature_trial
        signature_trial.run(req,args.output,args.signature_middle,base_only=True)
    elif args.signature:
        import signature_trial
        signature_trial.run(req,args.output,args.signature)
    elif args.signature_geometry:
        import signature_geometry
        signature_geometry.measure(req,args.output)
    elif args.self_axis:
        import numpy as np,self_axis
        with open(args.output,"xb") as out:np.save(out,self_axis.direction(req))
    elif args.signature_axis:
        import numpy as np,signature_trial
        u=signature_trial.direction(req)
        with open(args.output,"xb") as out:np.save(out,u)
    elif args.escape is not None:
        import escape
        escape.run(req,args.output,args.escape)
    elif args.geometry or args.pulse is not None:
        from pathlib import Path
        source=Path(__file__).with_name("basins.jsonl")
        if args.geometry:
            import tempfile,basin_geometry
            with tempfile.TemporaryDirectory() as tmp:
                basin_geometry.measure(req,source,Path(tmp))
                with open(args.output,"x",encoding="utf8") as f:
                    for p in sorted(Path(tmp).glob("g*.json")):
                        f.write(p.read_text(encoding="utf8")+"\n")
        else:
            import pulse
            pulse.sample(req,source,args.output,args.pulse)
    elif args.basins:
        import basins
        basins.sample(req,args.output)
    elif args.length_control:
        import length_control
        length_control.trial(req,args.output)
    elif args.transfer or args.menu_only:
        import transfer
        transfer.run(req,args.output,args.menu_only)
    elif args.selective or args.constrained:
        import selective
        selective.run(req,args.output,args.constrained)
    elif args.examples:
        import examples_trial
        examples_trial.run(req,args.output)
    elif args.triage:
        import triage
        triage.run(req,args.output)
    elif args.chat:
        import conversation
        conversation.run(req,args.output)
    elif args.retry_format:
        import retry_format
        retry_format.rerun(req,args.output)
    elif args.reversal:
        import reversal
        reversal.run(req,args.output)
    else:
        run(req,args.output)

if __name__=="__main__":
    main()
