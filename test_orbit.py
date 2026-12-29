from itertools import product
from collections import Counter
import json
import unittest

from score_orbit import ROOT, reference
from orbit_trial import views
from orbit_rules import compile_law, LAWS, policies, vote

class OrbitTest(unittest.TestCase):
    def test_all_matrices(self):
        for m in product(range(7),repeat=4):
            for k,law in enumerate(LAWS):
                y=reference(k,m)
                for v,c in zip(views(m),compile_law(*law)):
                    self.assertEqual(reference(k,v)*c%7,y)

    def test_one_error(self):
        for y,bad,pos in product(range(7),range(7),range(3)):
            row=[y]*3
            row[pos]=bad
            self.assertEqual(vote(row),y)
            for k,law in enumerate(LAWS):
                raw=[x*pow(c,-1,7)%7 for x,c in zip(row,compile_law(*law))]
                self.assertEqual(policies(k,[raw,[y,0,0],[0]*3,[0]*3])["gated"],y)

    def test_wrong_consensus(self):
        self.assertEqual(policies(0,[[1,5,1],[2,1,3],[0]*3,[0]*3])["gated"],2)

    def test_indistinguishable_orbit(self):
        m=(1,0,0,3)
        for x in range(1,7):
            for v in views(m):
                w=tuple(a*x%7 for a in v)
                self.assertEqual(reference(1,w),reference(3,w))
        flipped=(6,0,0,3)
        self.assertEqual((reference(1,flipped),reference(3,flipped)),(4,3))

    def test_balance(self):
        data=json.loads((ROOT/"orbit_items.json").read_text())
        self.assertEqual(Counter((k,reference(k,m)) for k,m in data),
                         Counter(product(range(4),range(7))))
        for k,m in data:
            self.assertEqual(len(set(map(tuple,views(m)))),3)
