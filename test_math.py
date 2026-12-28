"""Regression checks for evidence boundaries, offline."""
import unittest
from exact import counterexample, symbolic
from diagnose import threshold
from reason import trace, guards
from verify import theorem
from benchmark import tasks

class EvidenceTests(unittest.TestCase):
    def test_boundary(self):
        self.assertIsNone(threshold("x<3",1,9)["minimum_nonempty_cutoff"])
        self.assertEqual(threshold("x==x",-2,2)["minimum_nonempty_cutoff"],-2)
        self.assertEqual(threshold("x/x==1",-2,3)["largest_bad"],(0,"undefined"))

    def test_false_premise(self):
        self.assertEqual(guards("x>0",{"x":[-1,1]},["x>2"])["minimal_sets"],[])

    def test_multivariate_repair(self):
        result=guards("x*y>0",{"x":[-2,2],"y":[-2,2]},["x>0","y>0","x<0","y<0"])
        self.assertEqual({tuple(g["requires"]) for g in result["minimal_sets"]},
                         {("x>0","y>0"),("x<0","y<0")})

    def test_cancellation(self):
        s=symbolic("equal","x/x","1")
        self.assertTrue(s["identical"] and s["require"])
        self.assertEqual(counterexample("x/x==1",{"x":[0,0]})["tested"],0)

    def test_blocked_route(self):
        steps=[dict(id="A",routes=[],status="refuted"),
               dict(id="B",routes=[],status="supported"),
               dict(id="C",routes=[["A"]],status="derived")]
        self.assertEqual(trace(steps,"C")["status"],"blocked")
        steps[-1]["routes"].append(["B"])
        self.assertEqual(trace(steps,"C")["status"],"supported")

    def test_grammar(self):
        for x in ["x > 0; sorry","x / 2 == 3","x % 0 == 2","x % -2 == 0","f(x) > 0"]:
            with self.assertRaises((ValueError,SyntaxError)):
                theorem(x,0,10)

    def test_keys(self):
        for t in tasks():
            self.assertEqual(threshold(t["claim"],0,16)["minimum_nonempty_cutoff"],
                             t["options"][t["key"]])

if __name__=="__main__":
    unittest.main()
