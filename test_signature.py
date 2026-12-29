from itertools import product
import unittest
from response_law import identify,probe
from score_transfer import reference
from signature_trial import ARMS,matrix,M
from score_signature import select
class Signature(unittest.TestCase):
    def test_response(self):
        for a,b,c,d in product(range(-2,3),repeat=4):
            if a*d==b*c:continue
            for name in ("det","null","smith","sum"):
                self.assertEqual(probe(lambda m:reference(name,m),[[a,b],[c,d]]),name)
        with self.assertRaises(ValueError):probe(lambda m:0,[[1,1],[1,1]])
        self.assertIsNone(identify(3,7))
        self.assertIsNone(identify(1,1))

    def test_changes(self):
        for i,m in enumerate(M):
            op=("smith","null","sum","det")[i%4]
            y=reference(op,m)
            self.assertEqual(reference(op,matrix(i,3)),dict(det=-4*y,smith=2*y,null=y,sum=2*y-1)[op])

    def test_consistency_is_not_truth(self):
        row={k:[1,1,2,2] for k in ARMS}
        row["random"]=[0]*4
        choices,policies=select([row])
        self.assertEqual(choices,["random"])
        self.assertEqual(policies["adaptive"],[0])
