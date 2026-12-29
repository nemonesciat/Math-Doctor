/- Decoder correctness conditional on the four response laws.
   There is no claim that arbitrary black boxes obey them. -/
namespace Signature
inductive Op where
  | nullity | det | smith | combined
  deriving DecidableEq

def satisfiesLaw (op : Op) (y z : Int) : Prop :=
  match op with
  | .nullity => y = 0 ∧ z = 0
  | .det => y ≠ 0 ∧ z = -4*y
  | .smith => y ≥ 1 ∧ z = 2*y
  | .combined => y ≥ 2 ∧ z = 2*y - 1

def identify (y z : Int) : Option Op :=
  if y = 0 ∧ z = 0 then some .nullity
  else if y ≠ 0 ∧ z = -4*y then some .det
  else if y ≥ 1 ∧ z = 2*y then some .smith
  else if y ≥ 2 ∧ z = 2*y-1 then some .combined
  else none

theorem decoded (op : Op) (y z : Int) :
    identify y z = some op ↔ satisfiesLaw op y z := by
  cases op <;> simp only [identify, satisfiesLaw] <;> grind

theorem unique (a b : Op) (y z : Int) (ha : satisfiesLaw a y z) (hb : satisfiesLaw b y z) :
    a = b := by
  exact Option.some.inj (((decoded a y z).mpr ha).symm.trans ((decoded b y z).mpr hb))

#print axioms decoded
#print axioms unique
end Signature
