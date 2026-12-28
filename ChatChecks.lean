-- Matrices are listed in row-major order.
namespace ChatChecks
abbrev Matrix2 := Int × Int × Int × Int
def det : Matrix2 → Int
  | (a,b,c,d) => a*d-b*c
def mul : Matrix2 → Matrix2 → Matrix2
  | (a,b,c,d), (e,f,g,h) => (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def unitDet (m : Matrix2) : Prop := det m = 1 ∨ det m = -1
instance (m : Matrix2) : Decidable (unitDet m) := by unfold unitDet; infer_instance

theorem matrix0 : det (13, 7, 4, 3) = 11 := by decide
#print axioms matrix0

theorem matrix1 : unitDet (0, -1, 1, -7) ∧ unitDet (-4, 9, 3, -7) ∧
  mul (mul (0, -1, 1, -7) (16, 12, 28, 36)) (-4, 9, 3, -7) = (4,0,0,60) ∧ (0 : Int) < 4 ∧ (0 : Int) < 60 ∧ (60 : Int) % 4 = 0 := by decide
#print axioms matrix1

theorem checked4 : ∀ i : Fin 20, let x : Int := (i.val : Int) + (4); ((((3 : Int) * x) + (2 : Int)) > (11 : Int)) := by decide
#print axioms checked4

theorem checked5 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (3); (¬ ((((3 : Int) * x) + (2 : Int)) > (11 : Int))) := by decide
#print axioms checked5

theorem matrix3 : det (31, 17, 23, 14) = 43 := by decide
#print axioms matrix3

theorem matrix4 : unitDet (0, -1, -1, 2) ∧ unitDet (2, 5, -1, -2) ∧
  mul (mul (0, -1, -1, 2) (3, 8, 2, 5)) (2, 5, -1, -2) = (1,0,0,1) ∧ (0 : Int) < 1 ∧ (0 : Int) < 1 ∧ (1 : Int) % 1 = 0 := by decide
#print axioms matrix4

theorem checked10 : ∀ i : Fin 10, let x : Int := (i.val : Int) + (14); (((x * x) + (4 : Int)) ≥ (197 : Int)) := by decide
#print axioms checked10

theorem checked11 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (13); (¬ (((x * x) + (4 : Int)) ≥ (197 : Int))) := by decide
#print axioms checked11

theorem matrix6 : det (18, 24, 12, 16) = 0 := by decide
#print axioms matrix6

theorem matrix7 : unitDet (0, -1, 1, 12) ∧ unitDet (2, 7, -1, -3) ∧
  mul (mul (0, -1, 1, 12) (45, 30, 15, 35)) (2, 7, -1, -3) = (5,0,0,225) ∧ (0 : Int) < 5 ∧ (0 : Int) < 225 ∧ (225 : Int) % 5 = 0 := by decide
#print axioms matrix7

theorem checked16 : ∀ i : Fin 6, let x : Int := (i.val : Int) + (18); (((x % (5 : Int)) ≠ (2 : Int)) ∨ (x > (18 : Int))) := by decide
#print axioms checked16

theorem checked17 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (17); (¬ (((x % (5 : Int)) ≠ (2 : Int)) ∨ (x > (18 : Int)))) := by decide
#print axioms checked17

theorem matrix9 : det (26, 37, 19, 28) = 25 := by decide
#print axioms matrix9

theorem matrix10 : unitDet (0, -1, 1, -12) ∧ unitDet (-2, 7, 1, -4) ∧
  mul (mul (0, -1, 1, -12) (27, 18, 12, 21)) (-2, 7, 1, -4) = (3,0,0,117) ∧ (0 : Int) < 3 ∧ (0 : Int) < 117 ∧ (117 : Int) % 3 = 0 := by decide
#print axioms matrix10

theorem checked22 : ∀ i : Fin 13, let x : Int := (i.val : Int) + (11); (((x - (3 : Int)) * (x - (11 : Int))) ≥ (0 : Int)) := by decide
#print axioms checked22

theorem checked23 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (10); (¬ (((x - (3 : Int)) * (x - (11 : Int))) ≥ (0 : Int))) := by decide
#print axioms checked23

end ChatChecks
