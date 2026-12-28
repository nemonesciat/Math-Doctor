import json, subprocess, sys, unittest
from pathlib import Path

class Transport(unittest.TestCase):
    def test_recover(self):
        lines=[b"!"*65537,b"{",b'{"jsonrpc":"2.0","method":"tools/call","params":{"name":"missing"},"id":1}',
               b'{"jsonrpc":"2.0","method":"ping","id":2}']
        p=subprocess.run([sys.executable,"-I",str(Path(__file__).with_name("server.py"))],
              input=b"\n".join(lines)+b"\n",capture_output=True,timeout=10,check=True)
        a,b,c,d=map(json.loads,p.stdout.splitlines())
        self.assertEqual(a["error"]["code"],-32600)
        self.assertIn("error",b)
        self.assertTrue(c["result"]["isError"])
        self.assertEqual(d["result"],{})
