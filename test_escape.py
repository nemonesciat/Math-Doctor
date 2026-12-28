import itertools as it,unittest
from escape_policy import plan,eliminate

class Escape(unittest.TestCase):
    def test_minimal(self):
        # All 3-state directed graphs with nonempty rows. Brute-force policies.
        states=range(3)
        subsets=[s for n in (1,2,3) for s in it.combinations(states,n)]
        for goal in states:
            policies=[p for p in it.product(states,repeat=3)
                      if p[goal]==goal and all(p[p[i]]==goal for i in states)]
            for options in it.product(subsets,repeat=3):
                r=plan(options,goal)
                self.assertIn(tuple(r["policy"]),policies)
                def cost(p):return sum(p[i] not in options[i] for i in states if i!=goal)
                self.assertEqual(len(r["traps"]),min(map(cost,policies)))
                self.assertEqual(cost(r["policy"]),len(r["traps"]))
                for i in states:
                    if i!=goal:self.assertLess(r["distance"][r["policy"][i]],r["distance"][i])

    def test_eliminate(self):
        for g,x in it.product(range(4),repeat=2):
            for p in it.product(range(4),repeat=4):
                got,reject,cost=eliminate(4,x,lambda i:[p[i]],lambda j:j==g)
                self.assertEqual(got,g)
                self.assertEqual(len(reject),len(set(reject)))
                self.assertLessEqual(cost,3)
        with self.assertRaises(ValueError):eliminate(4,0,lambda i:[],lambda i:None)
