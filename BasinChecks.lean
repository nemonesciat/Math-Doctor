-- Matrices are listed in row-major order.
namespace BasinChecks
abbrev Matrix2 := Int × Int × Int × Int
def det : Matrix2 → Int
  | (a,b,c,d) => a*d-b*c
def mul : Matrix2 → Matrix2 → Matrix2
  | (a,b,c,d), (e,f,g,h) => (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def unitDet (m : Matrix2) : Prop := det m = 1 ∨ det m = -1
instance (m : Matrix2) : Decidable (unitDet m) := by unfold unitDet; infer_instance

theorem item0 : unitDet (-1, 0, 0, -1) ∧ unitDet (-1, 0, 0, -1) ∧
  mul (mul (-1, 0, 0, -1) (4, 0, 0, 20)) (-1, 0, 0, -1) = (4,0,0,20) ∧ (0 : Int) < 4 ∧ (0 : Int) < 20 ∧ (20 : Int) % 4 = 0 := by decide
#print axioms item0

theorem item1 : (((0 : Int) + 1) ≠ 0 ∨ ((0 : Int) + 2) ≠ 0 ∨ ((0 : Int) + 1) ≠ 0 ∨ ((0 : Int) + 2) ≠ 0 ∨ ((0 : Int) + 4) ≠ 0 ∨ ((0 : Int) + 2) ≠ 0) ∧ (((0 : Int) + 1*4 - 2*2) = 0 ∧ ((0 : Int) + 1*2 - 1*2) = 0 ∧ ((0 : Int) + 2*2 - 1*4) = 0) ∧ 3 - 1 = 2 := by decide
#print axioms item1

theorem item2 : unitDet (0, -1, -1, 2) ∧ unitDet (0, 1, -1, -3) ∧
  mul (mul (0, -1, -1, 2) (3, 6, 9, 3)) (0, 1, -1, -3) = (3,0,0,15) ∧ (0 : Int) < 3 ∧ (0 : Int) < 15 ∧ (15 : Int) % 3 = 0 ∧ (((0 : Int) + 3*3 - 6*9) ≠ 0 ∨ ((0 : Int) + 3*0 - 0*9) ≠ 0 ∨ ((0 : Int) + 6*0 - 0*3) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 15 + 1 = 16 := by decide
#print axioms item2

theorem item3 : det (4, 9, 3, 7) = 1 := by decide
#print axioms item3

theorem item4 : unitDet (0, -1, 1, -5) ∧ unitDet (-1, 4, 0, -1) ∧
  mul (mul (0, -1, 1, -5) (10, 4, 2, 8)) (-1, 4, 0, -1) = (2,0,0,36) ∧ (0 : Int) < 2 ∧ (0 : Int) < 36 ∧ (36 : Int) % 2 = 0 := by decide
#print axioms item4

theorem item5 : (((0 : Int) + 1*1 - 1*2) ≠ 0 ∨ ((0 : Int) + 1*1 - 0*2) ≠ 0 ∨ ((0 : Int) + 1*3 - 2*2) ≠ 0 ∨ ((0 : Int) + 1*1 - 0*1) ≠ 0 ∨ ((0 : Int) + 1*3 - 2*1) ≠ 0 ∨ ((0 : Int) + 0*3 - 2*1) ≠ 0) ∧ True ∧ 4 - 2 = 2 := by decide
#print axioms item5

theorem item6 : unitDet (-1, 0, 0, -1) ∧ unitDet (-1, 0, 0, -1) ∧
  mul (mul (-1, 0, 0, -1) (6, 0, 0, 24)) (-1, 0, 0, -1) = (6,0,0,24) ∧ (0 : Int) < 6 ∧ (0 : Int) < 24 ∧ (24 : Int) % 6 = 0 ∧ (((0 : Int) + 6*24 - 0*0) ≠ 0 ∨ ((0 : Int) + 6*0 - 0*0) ≠ 0 ∨ ((0 : Int) + 0*0 - 0*24) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 24 + 1 = 25 := by decide
#print axioms item6

theorem item7 : det (8, 7, 9, 6) = -15 := by decide
#print axioms item7

theorem item8 : unitDet (0, -1, 1, -3) ∧ unitDet (-1, 4, 0, -1) ∧
  mul (mul (0, -1, 1, -3) (15, 10, 5, 20)) (-1, 4, 0, -1) = (5,0,0,50) ∧ (0 : Int) < 5 ∧ (0 : Int) < 50 ∧ (50 : Int) % 5 = 0 := by decide
#print axioms item8

theorem item9 : (((0 : Int) + 1*1 - 2*2) ≠ 0 ∨ ((0 : Int) + 1*1 - 0*2) ≠ 0 ∨ ((0 : Int) + 2*1 - 0*1) ≠ 0 ∨ ((0 : Int) + 1*3 - 2*3) ≠ 0 ∨ ((0 : Int) + 1*1 - 0*3) ≠ 0 ∨ ((0 : Int) + 2*1 - 0*3) ≠ 0 ∨ ((0 : Int) + 2*3 - 1*3) ≠ 0 ∨ ((0 : Int) + 2*1 - 1*3) ≠ 0 ∨ ((0 : Int) + 1*1 - 1*3) ≠ 0) ∧ (((0 : Int) + 1*1*1 - 1*1*3 - 2*2*1 + 2*1*3 + 0*2*3 - 0*1*3) = 0) ∧ 3 - 2 = 1 := by decide
#print axioms item9

theorem item10 : unitDet (0, -1, 1, -2) ∧ unitDet (-1, 5, 1, -6) ∧
  mul (mul (0, -1, 1, -2) (8, 4, 12, 10)) (-1, 5, 1, -6) = (2,0,0,16) ∧ (0 : Int) < 2 ∧ (0 : Int) < 16 ∧ (16 : Int) % 2 = 0 ∧ (((0 : Int) + 8*10 - 4*12) ≠ 0 ∨ ((0 : Int) + 8*0 - 0*12) ≠ 0 ∨ ((0 : Int) + 4*0 - 0*10) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 16 + 1 = 17 := by decide
#print axioms item10

theorem item11 : det (2, 7, 4, 14) = 0 := by decide
#print axioms item11

theorem item12 : unitDet (0, -1, 1, -2) ∧ unitDet (-1, 4, 0, -1) ∧
  mul (mul (0, -1, 1, -2) (8, 12, 4, 16)) (-1, 4, 0, -1) = (4,0,0,20) ∧ (0 : Int) < 4 ∧ (0 : Int) < 20 ∧ (20 : Int) % 4 = 0 := by decide
#print axioms item12

theorem item13 : (((0 : Int) + 1*2*3 - 1*1*0 - 1*0*3 + 1*1*0 + 2*0*0 - 2*2*0) ≠ 0) ∧ True ∧ 3 - 3 = 0 := by decide
#print axioms item13

theorem item14 : unitDet (-1, 0, -2, -1) ∧ unitDet (-1, 2, 1, -3) ∧
  mul (mul (-1, 0, -2, -1) (9, 6, 6, 12)) (-1, 2, 1, -3) = (3,0,0,24) ∧ (0 : Int) < 3 ∧ (0 : Int) < 24 ∧ (24 : Int) % 3 = 0 ∧ (((0 : Int) + 9*12 - 6*6) ≠ 0 ∨ ((0 : Int) + 9*0 - 0*6) ≠ 0 ∨ ((0 : Int) + 6*0 - 0*12) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 24 + 1 = 25 := by decide
#print axioms item14

theorem item15 : det (11, 6, 5, 3) = 3 := by decide
#print axioms item15

end BasinChecks
