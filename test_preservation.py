import unittest
from review import review

class TestPreservation(unittest.TestCase):
    def test_same_matrix_different_question(self):
        orig={"matrix":[[16,12],[28,36]]}
        r=review("smith",orig,60,240,"math_rank",orig)
        self.assertEqual((r["status"],r["selected"],r["verified"]),("retained",60,True))

    def test_reject_wrong_problem(self):
        orig={"matrix":[[16,12],[28,36]]}
        r=review("det",orig,240,0,"math_rank",{"matrix":[[16,12],[32,24]]})
        self.assertEqual((r["status"],r["selected"],r["verified"]),("unmatched",240,False))

    def test_refusal_does_not_certify(self):
        orig=dict(claim="x>3",lower=0,upper=8)
        r=review("threshold",orig,0,2,"math_threshold",orig)
        self.assertFalse(r["verified"])
        self.assertEqual(r["selected"],0)

    def test_small_integer_preservation(self):
        for k in range(-2,3):
            orig=dict(claim=f"x >= {k}",lower=-3,upper=4)
            for draft in range(-3,5):
                for proposed in range(-3,5):
                    r=review("threshold",orig,draft,proposed,"math_threshold",orig)
                    self.assertEqual(r["selected"]==k,draft==k or proposed==k)
                    self.assertEqual(r["verified"],r["selected"]==k)
