-- Matrices are listed in row-major order.
namespace EscapeChecks
abbrev Matrix2 := Int × Int × Int × Int
def det : Matrix2 → Int
  | (a,b,c,d) => a*d-b*c
def mul : Matrix2 → Matrix2 → Matrix2
  | (a,b,c,d), (e,f,g,h) => (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def unitDet (m : Matrix2) : Prop := det m = 1 ∨ det m = -1
instance (m : Matrix2) : Decidable (unitDet m) := by unfold unitDet; infer_instance

theorem item0 : unitDet (-1, 0, 0, -1) ∧ unitDet (-1, 0, 0, -1) ∧
  mul (mul (-1, 0, 0, -1) (6, 0, 0, 30)) (-1, 0, 0, -1) = (6,0,0,30) ∧ (0 : Int) < 6 ∧ (0 : Int) < 30 ∧ (30 : Int) % 6 = 0 := by decide
#print axioms item0

theorem item1 : (((0 : Int) + 2) ≠ 0 ∨ ((0 : Int) + 3) ≠ 0 ∨ ((0 : Int) + 5) ≠ 0 ∨ ((0 : Int) + 4) ≠ 0 ∨ ((0 : Int) + 6) ≠ 0 ∨ ((0 : Int) + 10) ≠ 0) ∧ (((0 : Int) + 2*6 - 3*4) = 0 ∧ ((0 : Int) + 2*10 - 5*4) = 0 ∧ ((0 : Int) + 3*10 - 5*6) = 0) ∧ 3 - 1 = 2 := by decide
#print axioms item1

theorem item2 : unitDet (-1, 0, 6, -1) ∧ unitDet (1, 3, -2, -5) ∧
  mul (mul (-1, 0, 6, -1) (10, 6, 4, 8)) (1, 3, -2, -5) = (2,0,0,28) ∧ (0 : Int) < 2 ∧ (0 : Int) < 28 ∧ (28 : Int) % 2 = 0 ∧ (((0 : Int) + 10*8 - 6*4) ≠ 0 ∨ ((0 : Int) + 10*0 - 0*4) ≠ 0 ∨ ((0 : Int) + 6*0 - 0*8) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 28 + 1 = 29 := by decide
#print axioms item2

theorem item3 : det (13, 8, 8, 5) = 1 := by decide
#print axioms item3

theorem item4 : unitDet (0, -1, 1, -3) ∧ unitDet (-1, 5, 0, -1) ∧
  mul (mul (0, -1, 1, -3) (6, 4, 2, 10)) (-1, 5, 0, -1) = (2,0,0,26) ∧ (0 : Int) < 2 ∧ (0 : Int) < 26 ∧ (26 : Int) % 2 = 0 := by decide
#print axioms item4

theorem item5 : (((0 : Int) + 1*1 - 2*0) ≠ 0 ∨ ((0 : Int) + 1*1 - 0*0) ≠ 0 ∨ ((0 : Int) + 1*2 - 0*0) ≠ 0 ∨ ((0 : Int) + 2*1 - 0*1) ≠ 0 ∨ ((0 : Int) + 2*2 - 0*1) ≠ 0 ∨ ((0 : Int) + 0*2 - 0*1) ≠ 0) ∧ True ∧ 4 - 2 = 2 := by decide
#print axioms item5

theorem item6 : unitDet (-1, 0, 0, -1) ∧ unitDet (-1, 0, 0, -1) ∧
  mul (mul (-1, 0, 0, -1) (7, 0, 0, 21)) (-1, 0, 0, -1) = (7,0,0,21) ∧ (0 : Int) < 7 ∧ (0 : Int) < 21 ∧ (21 : Int) % 7 = 0 ∧ (((0 : Int) + 7*21 - 0*0) ≠ 0 ∨ ((0 : Int) + 7*0 - 0*0) ≠ 0 ∨ ((0 : Int) + 0*0 - 0*21) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 21 + 1 = 22 := by decide
#print axioms item6

theorem item7 : det (5, 9, 8, 14) = -2 := by decide
#print axioms item7

theorem item8 : unitDet (0, -1, 1, -3) ∧ unitDet (-1, 2, 1, -3) ∧
  mul (mul (0, -1, 1, -3) (12, 3, 9, 6)) (-1, 2, 1, -3) = (3,0,0,15) ∧ (0 : Int) < 3 ∧ (0 : Int) < 15 ∧ (15 : Int) % 3 = 0 := by decide
#print axioms item8

theorem item9 : (((0 : Int) + 1*2 - 1*0) ≠ 0 ∨ ((0 : Int) + 1*1 - 0*0) ≠ 0 ∨ ((0 : Int) + 1*1 - 0*2) ≠ 0 ∨ ((0 : Int) + 1*3 - 1*1) ≠ 0 ∨ ((0 : Int) + 1*1 - 0*1) ≠ 0 ∨ ((0 : Int) + 1*1 - 0*3) ≠ 0 ∨ ((0 : Int) + 0*3 - 2*1) ≠ 0 ∨ ((0 : Int) + 0*1 - 1*1) ≠ 0 ∨ ((0 : Int) + 2*1 - 1*3) ≠ 0) ∧ (((0 : Int) + 1*2*1 - 1*1*3 - 1*0*1 + 1*1*1 + 0*0*3 - 0*2*1) = 0) ∧ 3 - 2 = 1 := by decide
#print axioms item9

theorem item10 : unitDet (0, -1, -1, -3) ∧ unitDet (-1, 2, 1, -3) ∧
  mul (mul (0, -1, -1, -3) (2, 8, 6, 4)) (-1, 2, 1, -3) = (2,0,0,20) ∧ (0 : Int) < 2 ∧ (0 : Int) < 20 ∧ (20 : Int) % 2 = 0 ∧ (((0 : Int) + 2*4 - 8*6) ≠ 0 ∨ ((0 : Int) + 2*0 - 0*6) ≠ 0 ∨ ((0 : Int) + 8*0 - 0*4) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 20 + 1 = 21 := by decide
#print axioms item10

theorem item11 : det (9, 6, 6, 4) = 0 := by decide
#print axioms item11

theorem item12 : unitDet (0, -1, -1, 4) ∧ unitDet (0, 1, -1, -3) ∧
  mul (mul (0, -1, -1, 4) (6, 12, 9, 3)) (0, 1, -1, -3) = (3,0,0,30) ∧ (0 : Int) < 3 ∧ (0 : Int) < 30 ∧ (30 : Int) % 3 = 0 := by decide
#print axioms item12

theorem item13 : (((0 : Int) + 1*3*1 - 1*0*1 - 0*2*1 + 0*0*0 + 1*2*1 - 1*3*0) ≠ 0) ∧ True ∧ 3 - 3 = 0 := by decide
#print axioms item13

theorem item14 : unitDet (0, -1, 1, 1) ∧ unitDet (1, 4, -1, -3) ∧
  mul (mul (0, -1, 1, 1) (10, 5, 15, 20)) (1, 4, -1, -3) = (5,0,0,25) ∧ (0 : Int) < 5 ∧ (0 : Int) < 25 ∧ (25 : Int) % 5 = 0 ∧ (((0 : Int) + 10*20 - 5*15) ≠ 0 ∨ ((0 : Int) + 10*0 - 0*15) ≠ 0 ∨ ((0 : Int) + 5*0 - 0*20) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 25 + 1 = 26 := by decide
#print axioms item14

theorem item15 : det (9, 4, 6, 3) = 3 := by decide
#print axioms item15

end EscapeChecks
