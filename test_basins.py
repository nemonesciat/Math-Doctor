from itertools import product
import unittest
from repair_map import diagnose

def solves(t,g):
    # Independent bounded-time test. Global convergence implies arrival in n-1.
    x=list(range(len(t)))
    for _ in range(len(t)-1):x=[t[i] for i in x]
    return t[g]==g and all(i==g for i in x)

class Repair(unittest.TestCase):
    def test_all_four_state_maps(self):
        maps=list(product(range(4),repeat=4))
        for g in range(4):
            valid=[u for u in maps if solves(u,g)]
            for t in maps:
                r=diagnose(t,g)
                self.assertTrue(solves(r["patched"],g))
                self.assertEqual(r["basin"]==4,solves(t,g))
                self.assertEqual(len(r["edits"]),min(sum(x!=y for x,y in zip(t,u)) for u in valid))
    def test_invalid(self):
        for t in ([],[False],[1],[0,-1]):
            with self.assertRaises(ValueError):diagnose(t,0)
