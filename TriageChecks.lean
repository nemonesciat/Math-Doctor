-- Matrices are listed in row-major order.
namespace TriageChecks
abbrev Matrix2 := Int × Int × Int × Int
def det : Matrix2 → Int
  | (a,b,c,d) => a*d-b*c
def mul : Matrix2 → Matrix2 → Matrix2
  | (a,b,c,d), (e,f,g,h) => (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def unitDet (m : Matrix2) : Prop := det m = 1 ∨ det m = -1
instance (m : Matrix2) : Decidable (unitDet m) := by unfold unitDet; infer_instance

theorem matrix0 : det (4, 1, 2, 3) = 10 := by decide
#print axioms matrix0

theorem matrix1 : unitDet (-1, 0, 0, -1) ∧ unitDet (-1, 0, 0, -1) ∧
  mul (mul (-1, 0, 0, -1) (2, 0, 0, 8)) (-1, 0, 0, -1) = (2,0,0,8) ∧ (0 : Int) < 2 ∧ (0 : Int) < 8 ∧ (8 : Int) % 2 = 0 := by decide
#print axioms matrix1

theorem checked4 : ∀ i : Fin 17, let x : Int := (i.val : Int) + (7); (x ≥ (7 : Int)) := by decide
#print axioms checked4

theorem checked5 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (6); (¬ (x ≥ (7 : Int))) := by decide
#print axioms checked5

theorem matrix3 : det (29, 17, 34, 20) = 2 := by decide
#print axioms matrix3

theorem matrix4 : unitDet (0, -1, -1, -1) ∧ unitDet (-1, 4, 1, -5) ∧
  mul (mul (0, -1, -1, -1) (14, 21, 35, 28)) (-1, 4, 1, -5) = (7,0,0,49) ∧ (0 : Int) < 7 ∧ (0 : Int) < 49 ∧ (49 : Int) % 7 = 0 := by decide
#print axioms matrix4

theorem checked10 : ∀ i : Fin 10, let x : Int := (i.val : Int) + (14); (((x % (4 : Int)) ≠ (1 : Int)) ∨ (x > (15 : Int))) := by decide
#print axioms checked10

theorem checked11 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (13); (¬ (((x % (4 : Int)) ≠ (1 : Int)) ∨ (x > (15 : Int)))) := by decide
#print axioms checked11

theorem matrix6 : det (5, 10, 2, 4) = 0 := by decide
#print axioms matrix6

theorem matrix7 : unitDet (-1, 0, 0, -1) ∧ unitDet (-1, 0, 0, -1) ∧
  mul (mul (-1, 0, 0, -1) (1, 0, 0, 9)) (-1, 0, 0, -1) = (1,0,0,9) ∧ (0 : Int) < 1 ∧ (0 : Int) < 9 ∧ (9 : Int) % 1 = 0 := by decide
#print axioms matrix7

theorem checked16 : ∀ i : Fin 18, let x : Int := (i.val : Int) + (6); (((2 : Int) * x) > (10 : Int)) := by decide
#print axioms checked16

theorem checked17 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (5); (¬ (((2 : Int) * x) > (10 : Int))) := by decide
#print axioms checked17

theorem matrix9 : det (43, 32, 26, 19) = -15 := by decide
#print axioms matrix9

theorem matrix10 : unitDet (0, -1, 1, 1) ∧ unitDet (2, 9, -1, -4) ∧
  mul (mul (0, -1, 1, 1) (18, 30, 24, 54)) (2, 9, -1, -4) = (6,0,0,42) ∧ (0 : Int) < 6 ∧ (0 : Int) < 42 ∧ (42 : Int) % 6 = 0 := by decide
#print axioms matrix10

theorem checked22 : ∀ i : Fin 5, let x : Int := (i.val : Int) + (19); (((x - (6 : Int)) * (x - (19 : Int))) ≥ (0 : Int)) := by decide
#print axioms checked22

theorem checked23 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (18); (¬ (((x - (6 : Int)) * (x - (19 : Int))) ≥ (0 : Int))) := by decide
#print axioms checked23

theorem matrix12 : det (7, 0, 9, 6) = 42 := by decide
#print axioms matrix12

theorem matrix13 : unitDet (0, -1, 1, 0) ∧ unitDet (0, 1, -1, 0) ∧
  mul (mul (0, -1, 1, 0) (4, 0, 0, 4)) (0, 1, -1, 0) = (4,0,0,4) ∧ (0 : Int) < 4 ∧ (0 : Int) < 4 ∧ (4 : Int) % 4 = 0 := by decide
#print axioms matrix13

theorem checked28 : ∀ i : Fin 11, let x : Int := (i.val : Int) + (13); ((x + (2 : Int)) ≥ (15 : Int)) := by decide
#print axioms checked28

theorem checked29 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (12); (¬ ((x + (2 : Int)) ≥ (15 : Int))) := by decide
#print axioms checked29

theorem matrix15 : det (27, 16, 38, 23) = 13 := by decide
#print axioms matrix15

theorem matrix16 : unitDet (0, -1, 1, -12) ∧ unitDet (-2, 9, 1, -5) ∧
  mul (mul (0, -1, 1, -12) (42, 12, 30, 54)) (-2, 9, 1, -5) = (6,0,0,318) ∧ (0 : Int) < 6 ∧ (0 : Int) < 318 ∧ (318 : Int) % 6 = 0 := by decide
#print axioms matrix16

theorem checked34 : ∀ i : Fin 5, let x : Int := (i.val : Int) + (19); (((x * x) + (13 : Int)) ≥ (340 : Int)) := by decide
#print axioms checked34

theorem checked35 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (18); (¬ (((x * x) + (13 : Int)) ≥ (340 : Int))) := by decide
#print axioms checked35

end TriageChecks
