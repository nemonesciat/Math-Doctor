-- Matrices are listed in row-major order.
namespace SignatureBase
abbrev Matrix2 := Int × Int × Int × Int
def det : Matrix2 → Int
  | (a,b,c,d) => a*d-b*c
def mul : Matrix2 → Matrix2 → Matrix2
  | (a,b,c,d), (e,f,g,h) => (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def unitDet (m : Matrix2) : Prop := det m = 1 ∨ det m = -1
instance (m : Matrix2) : Decidable (unitDet m) := by unfold unitDet; infer_instance

theorem item0 : unitDet (0, -1, 1, 5) ∧ unitDet (2, 5, -1, -2) ∧
  mul (mul (0, -1, 1, 5) (12, 4, 8, 20)) (2, 5, -1, -2) = (4,0,0,52) ∧ (0 : Int) < 4 ∧ (0 : Int) < 52 ∧ (52 : Int) % 4 = 0 := by decide
#print axioms item0

theorem item1 : (((0 : Int) + 1) ≠ 0 ∨ ((0 : Int) + 3) ≠ 0 ∨ ((0 : Int) + 4) ≠ 0 ∨ ((0 : Int) + 2) ≠ 0 ∨ ((0 : Int) + 6) ≠ 0 ∨ ((0 : Int) + 8) ≠ 0) ∧ (((0 : Int) + 1*6 - 3*2) = 0 ∧ ((0 : Int) + 1*8 - 4*2) = 0 ∧ ((0 : Int) + 3*8 - 4*6) = 0) ∧ 3 - 1 = 2 := by decide
#print axioms item1

theorem item2 : unitDet (0, -1, 1, -2) ∧ unitDet (-1, 3, 0, -1) ∧
  mul (mul (0, -1, 1, -2) (14, 7, 7, 21)) (-1, 3, 0, -1) = (7,0,0,35) ∧ (0 : Int) < 7 ∧ (0 : Int) < 35 ∧ (35 : Int) % 7 = 0 ∧ (((0 : Int) + 14*21 - 7*7) ≠ 0 ∨ ((0 : Int) + 14*0 - 0*7) ≠ 0 ∨ ((0 : Int) + 7*0 - 0*21) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 35 + 1 = 36 := by decide
#print axioms item2

theorem item3 : det (8, 5, 3, 2) = 1 := by decide
#print axioms item3

theorem item4 : unitDet (0, -1, -1, 3) ∧ unitDet (0, 1, -1, -2) ∧
  mul (mul (0, -1, -1, 3) (4, 12, 8, 4)) (0, 1, -1, -2) = (4,0,0,20) ∧ (0 : Int) < 4 ∧ (0 : Int) < 20 ∧ (20 : Int) % 4 = 0 := by decide
#print axioms item4

theorem item5 : (((0 : Int) + 2*2 - 0*1) ≠ 0 ∨ ((0 : Int) + 2*4 - 5*1) ≠ 0 ∨ ((0 : Int) + 0*4 - 5*2) ≠ 0) ∧ True ∧ 3 - 2 = 1 := by decide
#print axioms item5

theorem item6 : unitDet (0, -1, 1, -3) ∧ unitDet (-1, 4, 0, -1) ∧
  mul (mul (0, -1, 1, -3) (9, 3, 3, 12)) (-1, 4, 0, -1) = (3,0,0,33) ∧ (0 : Int) < 3 ∧ (0 : Int) < 33 ∧ (33 : Int) % 3 = 0 ∧ (((0 : Int) + 9*12 - 3*3) ≠ 0 ∨ ((0 : Int) + 9*0 - 0*3) ≠ 0 ∨ ((0 : Int) + 3*0 - 0*12) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 33 + 1 = 34 := by decide
#print axioms item6

theorem item7 : det (12, 7, 7, 4) = -1 := by decide
#print axioms item7

theorem item8 : unitDet (-1, 0, 0, -1) ∧ unitDet (-1, 0, 0, -1) ∧
  mul (mul (-1, 0, 0, -1) (8, 0, 0, 32)) (-1, 0, 0, -1) = (8,0,0,32) ∧ (0 : Int) < 8 ∧ (0 : Int) < 32 ∧ (32 : Int) % 8 = 0 := by decide
#print axioms item8

theorem item9 : (((0 : Int) + 2*0 - 0*4) ≠ 0 ∨ ((0 : Int) + 2*2 - 1*4) ≠ 0 ∨ ((0 : Int) + 0*2 - 1*0) ≠ 0 ∨ ((0 : Int) + 2*1 - 0*3) ≠ 0 ∨ ((0 : Int) + 2*0 - 1*3) ≠ 0 ∨ ((0 : Int) + 0*0 - 1*1) ≠ 0 ∨ ((0 : Int) + 4*1 - 0*3) ≠ 0 ∨ ((0 : Int) + 4*0 - 2*3) ≠ 0 ∨ ((0 : Int) + 0*0 - 2*1) ≠ 0) ∧ (((0 : Int) + 2*0*0 - 2*2*1 - 0*4*0 + 0*2*3 + 1*4*1 - 1*0*3) = 0) ∧ 3 - 2 = 1 := by decide
#print axioms item9

theorem item10 : unitDet (0, -1, -1, 2) ∧ unitDet (0, 1, -1, -2) ∧
  mul (mul (0, -1, -1, 2) (4, 8, 8, 4)) (0, 1, -1, -2) = (4,0,0,12) ∧ (0 : Int) < 4 ∧ (0 : Int) < 12 ∧ (12 : Int) % 4 = 0 ∧ (((0 : Int) + 4*4 - 8*8) ≠ 0 ∨ ((0 : Int) + 4*0 - 0*8) ≠ 0 ∨ ((0 : Int) + 8*0 - 0*4) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 12 + 1 = 13 := by decide
#print axioms item10

theorem item11 : det (3, 9, 2, 6) = 0 := by decide
#print axioms item11

theorem item12 : unitDet (0, -1, -1, 1) ∧ unitDet (2, 5, -1, -2) ∧
  mul (mul (0, -1, -1, 1) (5, 15, 10, 25)) (2, 5, -1, -2) = (5,0,0,5) ∧ (0 : Int) < 5 ∧ (0 : Int) < 5 ∧ (5 : Int) % 5 = 0 := by decide
#print axioms item12

theorem item13 : (((0 : Int) + 1*2*8 - 1*3*4 - 1*1*8 + 1*3*1 + 1*1*4 - 1*2*1) ≠ 0) ∧ True ∧ 3 - 3 = 0 := by decide
#print axioms item13

theorem item14 : unitDet (0, -1, 1, -4) ∧ unitDet (-1, 2, 0, -1) ∧
  mul (mul (0, -1, 1, -4) (16, 8, 4, 8)) (-1, 2, 0, -1) = (4,0,0,24) ∧ (0 : Int) < 4 ∧ (0 : Int) < 24 ∧ (24 : Int) % 4 = 0 ∧ (((0 : Int) + 16*8 - 8*4) ≠ 0 ∨ ((0 : Int) + 16*0 - 0*4) ≠ 0 ∨ ((0 : Int) + 8*0 - 0*8) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 24 + 1 = 25 := by decide
#print axioms item14

theorem item15 : det (10, 8, 9, 7) = -2 := by decide
#print axioms item15

end SignatureBase
