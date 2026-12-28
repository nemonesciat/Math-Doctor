"""Synthetic checks of the router, independent of any model."""
import unittest
from score_selective import integer, orders, independent, tasks

class Routing(unittest.TestCase):
    def test_parser(self):
        self.assertEqual(integer(" **-15** "),-15)
        for s in ("15 × 2","answer 3","1/2","3.0","", "2\nwhy"):
            self.assertIsNone(integer(s))

    def test_priorities(self):
        a=[3,4,None,1]
        b=[3,1,None,1]
        r=orders(a,b,["KEEP","CHECK","?","KEEP"])
        self.assertEqual(r["choice"][:2],[1,2])
        self.assertEqual(set(r["disagreement"][:2]),{1,2})
        self.assertEqual(r["combined"][0],1)
        for order in r.values():
            self.assertEqual(sorted(order),[0,1,2,3])

    def test_independent_key(self):
        self.assertEqual(independent("nullity",dict(matrix=[[1,2,3],[2,4,6]])),2)
        self.assertEqual(independent("nullity",dict(matrix=[[0,0]])),2)
        self.assertEqual(independent("det",dict(matrix=[[0,2],[3,0]])),-6)
        self.assertEqual(independent("smith",dict(matrix=[[0,2],[3,0]])),6)
        self.assertEqual(len(set(q for _,_,q in tasks())),24)
