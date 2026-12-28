-- Matrices are listed in row-major order.
namespace TransferChecks
abbrev Matrix2 := Int × Int × Int × Int
def det : Matrix2 → Int
  | (a,b,c,d) => a*d-b*c
def mul : Matrix2 → Matrix2 → Matrix2
  | (a,b,c,d), (e,f,g,h) => (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def unitDet (m : Matrix2) : Prop := det m = 1 ∨ det m = -1
instance (m : Matrix2) : Decidable (unitDet m) := by unfold unitDet; infer_instance

theorem item0 : unitDet (-1, 0, 0, -1) ∧ unitDet (-1, 0, 0, -1) ∧
  mul (mul (-1, 0, 0, -1) (2, 0, 0, 14)) (-1, 0, 0, -1) = (2,0,0,14) ∧ (0 : Int) < 2 ∧ (0 : Int) < 14 ∧ (14 : Int) % 2 = 0 := by decide
#print axioms item0

theorem item1 : (((0 : Int) + 1*1 - 1*0) ≠ 0 ∨ ((0 : Int) + 1*1 - 0*0) ≠ 0 ∨ ((0 : Int) + 1*1 - 0*1) ≠ 0) ∧ True ∧ 3 - 2 = 1 := by decide
#print axioms item1

theorem item2 : unitDet (-1, 0, 0, -1) ∧ unitDet (-1, 0, 0, -1) ∧
  mul (mul (-1, 0, 0, -1) (3, 0, 0, 15)) (-1, 0, 0, -1) = (3,0,0,15) ∧ (0 : Int) < 3 ∧ (0 : Int) < 15 ∧ (15 : Int) % 3 = 0 ∧ (((0 : Int) + 3*15 - 0*0) ≠ 0 ∨ ((0 : Int) + 3*0 - 0*0) ≠ 0 ∨ ((0 : Int) + 0*0 - 0*15) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 15 + 1 = 16 := by decide
#print axioms item2

theorem item3 : det (2, 3, 5, 7) = -1 := by decide
#print axioms item3

theorem item4 : unitDet (0, -1, 1, -2) ∧ unitDet (-1, 2, 0, -1) ∧
  mul (mul (0, -1, 1, -2) (10, 5, 5, 10)) (-1, 2, 0, -1) = (5,0,0,15) ∧ (0 : Int) < 5 ∧ (0 : Int) < 15 ∧ (15 : Int) % 5 = 0 := by decide
#print axioms item4

theorem item5 : (((0 : Int) + 1) ≠ 0 ∨ ((0 : Int) + 2) ≠ 0 ∨ ((0 : Int) + 4) ≠ 0 ∨ ((0 : Int) + 3) ≠ 0 ∨ ((0 : Int) + 6) ≠ 0 ∨ ((0 : Int) + 12) ≠ 0) ∧ (((0 : Int) + 1*6 - 2*3) = 0 ∧ ((0 : Int) + 1*12 - 4*3) = 0 ∧ ((0 : Int) + 2*12 - 4*6) = 0) ∧ 3 - 1 = 2 := by decide
#print axioms item5

theorem item6 : unitDet (0, -1, -1, 3) ∧ unitDet (0, 1, -1, -2) ∧
  mul (mul (0, -1, -1, 3) (2, 6, 4, 2)) (0, 1, -1, -2) = (2,0,0,10) ∧ (0 : Int) < 2 ∧ (0 : Int) < 10 ∧ (10 : Int) % 2 = 0 ∧ (((0 : Int) + 2*2 - 6*4) ≠ 0 ∨ ((0 : Int) + 2*0 - 0*4) ≠ 0 ∨ ((0 : Int) + 6*0 - 0*2) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 10 + 1 = 11 := by decide
#print axioms item6

theorem item7 : det (4, 6, 2, 3) = 0 := by decide
#print axioms item7

theorem item8 : unitDet (0, -1, -1, 2) ∧ unitDet (0, 1, -1, -3) ∧
  mul (mul (0, -1, -1, 2) (4, 8, 12, 4)) (0, 1, -1, -3) = (4,0,0,20) ∧ (0 : Int) < 4 ∧ (0 : Int) < 20 ∧ (20 : Int) % 4 = 0 := by decide
#print axioms item8

theorem item9 : (((0 : Int) + 2*1 - 0*0) ≠ 0 ∨ ((0 : Int) + 2*2 - 1*0) ≠ 0 ∨ ((0 : Int) + 2*1 - 0*0) ≠ 0 ∨ ((0 : Int) + 0*2 - 1*1) ≠ 0 ∨ ((0 : Int) + 0*1 - 0*1) ≠ 0 ∨ ((0 : Int) + 1*1 - 0*2) ≠ 0) ∧ True ∧ 4 - 2 = 2 := by decide
#print axioms item9

theorem item10 : unitDet (0, -1, 1, -2) ∧ unitDet (-1, 4, 0, -1) ∧
  mul (mul (0, -1, 1, -2) (4, 2, 2, 8)) (-1, 4, 0, -1) = (2,0,0,14) ∧ (0 : Int) < 2 ∧ (0 : Int) < 14 ∧ (14 : Int) % 2 = 0 ∧ (((0 : Int) + 4*8 - 2*2) ≠ 0 ∨ ((0 : Int) + 4*0 - 0*2) ≠ 0 ∨ ((0 : Int) + 2*0 - 0*8) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 14 + 1 = 15 := by decide
#print axioms item10

theorem item11 : det (3, 5, 4, 2) = -14 := by decide
#print axioms item11

theorem item12 : unitDet (0, -1, 1, 2) ∧ unitDet (1, 3, -1, -2) ∧
  mul (mul (0, -1, 1, 2) (9, 3, 6, 9)) (1, 3, -1, -2) = (3,0,0,21) ∧ (0 : Int) < 3 ∧ (0 : Int) < 21 ∧ (21 : Int) % 3 = 0 := by decide
#print axioms item12

theorem item13 : (((0 : Int) + 2) ≠ 0 ∨ ((0 : Int) + 2) ≠ 0 ∨ ((0 : Int) + 2) ≠ 0 ∨ ((0 : Int) + 2) ≠ 0 ∨ ((0 : Int) + 1) ≠ 0 ∨ ((0 : Int) + 1) ≠ 0 ∨ ((0 : Int) + 1) ≠ 0 ∨ ((0 : Int) + 1) ≠ 0) ∧ (((0 : Int) + 2*1 - 2*1) = 0 ∧ ((0 : Int) + 2*1 - 2*1) = 0 ∧ ((0 : Int) + 2*1 - 2*1) = 0 ∧ ((0 : Int) + 2*1 - 2*1) = 0 ∧ ((0 : Int) + 2*1 - 2*1) = 0 ∧ ((0 : Int) + 2*1 - 2*1) = 0) ∧ 4 - 1 = 3 := by decide
#print axioms item13

theorem item14 : unitDet (0, -1, 1, -2) ∧ unitDet (-1, 3, 0, -1) ∧
  mul (mul (0, -1, 1, -2) (10, 5, 5, 15)) (-1, 3, 0, -1) = (5,0,0,25) ∧ (0 : Int) < 5 ∧ (0 : Int) < 25 ∧ (25 : Int) % 5 = 0 ∧ (((0 : Int) + 10*15 - 5*5) ≠ 0 ∨ ((0 : Int) + 10*0 - 0*5) ≠ 0 ∨ ((0 : Int) + 5*0 - 0*15) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 25 + 1 = 26 := by decide
#print axioms item14

theorem item15 : det (12, 11, 9, 8) = -3 := by decide
#print axioms item15

theorem item16 : unitDet (0, -1, 1, -2) ∧ unitDet (-1, 3, 0, -1) ∧
  mul (mul (0, -1, 1, -2) (12, 6, 6, 18)) (-1, 3, 0, -1) = (6,0,0,30) ∧ (0 : Int) < 6 ∧ (0 : Int) < 30 ∧ (30 : Int) % 6 = 0 := by decide
#print axioms item16

theorem item17 : (((0 : Int) + 1*4 - 2*2) ≠ 0 ∨ ((0 : Int) + 1*2 - 1*2) ≠ 0 ∨ ((0 : Int) + 2*2 - 1*4) ≠ 0 ∨ ((0 : Int) + 1*1 - 2*0) ≠ 0 ∨ ((0 : Int) + 1*0 - 1*0) ≠ 0 ∨ ((0 : Int) + 2*0 - 1*1) ≠ 0 ∨ ((0 : Int) + 2*1 - 4*0) ≠ 0 ∨ ((0 : Int) + 2*0 - 2*0) ≠ 0 ∨ ((0 : Int) + 4*0 - 2*1) ≠ 0) ∧ (((0 : Int) + 1*4*0 - 1*2*1 - 2*2*0 + 2*2*0 + 1*2*1 - 1*4*0) = 0) ∧ 3 - 2 = 1 := by decide
#print axioms item17

theorem item18 : unitDet (0, -1, 1, -1) ∧ unitDet (-1, 2, 1, -3) ∧
  mul (mul (0, -1, 1, -1) (6, 3, 9, 6)) (-1, 2, 1, -3) = (3,0,0,3) ∧ (0 : Int) < 3 ∧ (0 : Int) < 3 ∧ (3 : Int) % 3 = 0 ∧ (((0 : Int) + 6*6 - 3*9) ≠ 0 ∨ ((0 : Int) + 6*0 - 0*9) ≠ 0 ∨ ((0 : Int) + 3*0 - 0*6) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 3 + 1 = 4 := by decide
#print axioms item18

theorem item19 : det (1, 2, 3, 9) = 3 := by decide
#print axioms item19

theorem item20 : unitDet (0, -1, 1, -2) ∧ unitDet (-1, 3, 0, -1) ∧
  mul (mul (0, -1, 1, -2) (8, 16, 4, 12)) (-1, 3, 0, -1) = (4,0,0,8) ∧ (0 : Int) < 4 ∧ (0 : Int) < 8 ∧ (8 : Int) % 4 = 0 := by decide
#print axioms item20

theorem item21 : (((0 : Int) + 1*2*2 - 1*0*0 - 0*0*2 + 0*0*0 + 0*0*0 - 0*2*0) ≠ 0) ∧ True ∧ 3 - 3 = 0 := by decide
#print axioms item21

theorem item22 : unitDet (0, -1, 1, -2) ∧ unitDet (-1, 4, 0, -1) ∧
  mul (mul (0, -1, 1, -2) (8, 4, 4, 16)) (-1, 4, 0, -1) = (4,0,0,28) ∧ (0 : Int) < 4 ∧ (0 : Int) < 28 ∧ (28 : Int) % 4 = 0 ∧ (((0 : Int) + 8*16 - 4*4) ≠ 0 ∨ ((0 : Int) + 8*0 - 0*4) ≠ 0 ∨ ((0 : Int) + 4*0 - 0*16) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 28 + 1 = 29 := by decide
#print axioms item22

theorem item23 : det (7, 3, 2, 5) = 29 := by decide
#print axioms item23

end TransferChecks
