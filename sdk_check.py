"""Exercise an installed preview wheel through the official Python MCP client."""
import asyncio
import json
import os
from pathlib import Path
import sys
import tempfile
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def check():
    exe=Path(sys.executable).parent/("math-doctor.exe" if os.name=="nt" else "math-doctor")
    if not exe.is_file():
        raise RuntimeError("Install the wheel in this virtual environment first")
    with tempfile.TemporaryDirectory() as tmp:
        config=StdioServerParameters(command=str(exe),args=[],cwd=tmp,env={"PATH":os.environ["PATH"]})
        async with stdio_client(config) as (reader,writer):
            async with ClientSession(reader,writer) as s:
                info=await s.initialize()
                assert info.serverInfo.name=="math-doctor"
                tools=(await s.list_tools()).tools
                assert len(tools)==9 and len({t.name for t in tools})==9
                async def call(name, **kw):
                    r=await s.call_tool("math_"+name,kw)
                    if r.isError:
                        raise RuntimeError(r.content[0].text)
                    return json.loads(r.content[0].text)
                assert (await call("rank",matrix=[[3,8],[2,5]]))["determinant"]=="-1"
                assert (await call("threshold",claim="2*x>5",lower=0,upper=9))["minimum_nonempty_cutoff"]==3
                assert (await call("symbolic",action="equal",expression="x/x",rhs="1"))["require"]
                assert (await call("counterexample",claim="x>0",domains={"x":[0,2]}))["witness"]=={"x":0}
                assert (await call("audit",claim="a implies b",relation="implication"))["obligations"]
                assert (await call("trace",steps=[dict(id="a",routes=[],status="open")],goal="a"))["status"]=="open"
                assert (await call("guards",claim="x>0",domains={"x":[0,2]},candidates=["x!=0"]))["minimal_sets"]
                assert (await call("lean",claim="x+1>0",cutoff=0))["checked"]
                assert (await s.call_tool("math_rank",{"matrix":[[1],[1,2]]})).isError
                inputs={"claim":"x>2","lower":0,"upper":4}
                assert (await call("review",quantity="threshold",original=inputs,draft=2,proposal=3,
                                   tool="math_threshold",arguments=inputs))["verified"]
                await s.send_ping()
                print("Installed MCP wheel passed nine calls, malformed matrix and ping.")

if __name__=="__main__":
    asyncio.run(check())
