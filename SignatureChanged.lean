-- Matrices are listed in row-major order.
namespace SignatureChanged
abbrev Matrix2 := Int × Int × Int × Int
def det : Matrix2 → Int
  | (a,b,c,d) => a*d-b*c
def mul : Matrix2 → Matrix2 → Matrix2
  | (a,b,c,d), (e,f,g,h) => (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def unitDet (m : Matrix2) : Prop := det m = 1 ∨ det m = -1
instance (m : Matrix2) : Decidable (unitDet m) := by unfold unitDet; infer_instance

theorem item0 : unitDet (0, -1, -1, -5) ∧ unitDet (-1, 2, 2, -5) ∧
  mul (mul (0, -1, -1, -5) (8, 24, 40, 16)) (-1, 2, 2, -5) = (8,0,0,104) ∧ (0 : Int) < 8 ∧ (0 : Int) < 104 ∧ (104 : Int) % 8 = 0 := by decide
#print axioms item0

theorem item1 : (((0 : Int) + 8) ≠ 0 ∨ ((0 : Int) + 6) ≠ 0 ∨ ((0 : Int) + 2) ≠ 0 ∨ ((0 : Int) + 16) ≠ 0 ∨ ((0 : Int) + 12) ≠ 0 ∨ ((0 : Int) + 4) ≠ 0) ∧ (((0 : Int) + 8*12 - 6*16) = 0 ∧ ((0 : Int) + 8*4 - 2*16) = 0 ∧ ((0 : Int) + 6*4 - 2*12) = 0) ∧ 3 - 1 = 2 := by decide
#print axioms item1

theorem item2 : unitDet (0, -1, -1, 2) ∧ unitDet (0, 1, -1, -3) ∧
  mul (mul (0, -1, -1, 2) (14, 28, 42, 14)) (0, 1, -1, -3) = (14,0,0,70) ∧ (0 : Int) < 14 ∧ (0 : Int) < 70 ∧ (70 : Int) % 14 = 0 ∧ (((0 : Int) + 14*14 - 28*42) ≠ 0 ∨ ((0 : Int) + 14*0 - 0*42) ≠ 0 ∨ ((0 : Int) + 28*0 - 0*14) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 70 + 1 = 71 := by decide
#print axioms item2

theorem item3 : det (10, 16, 4, 6) = -4 := by decide
#print axioms item3

theorem item4 : unitDet (0, -1, 1, -3) ∧ unitDet (-1, 2, 0, -1) ∧
  mul (mul (0, -1, 1, -3) (24, 8, 8, 16)) (-1, 2, 0, -1) = (8,0,0,40) ∧ (0 : Int) < 8 ∧ (0 : Int) < 40 ∧ (40 : Int) % 8 = 0 := by decide
#print axioms item4

theorem item5 : (((0 : Int) + 10*4 - 0*8) ≠ 0 ∨ ((0 : Int) + 10*2 - 4*8) ≠ 0 ∨ ((0 : Int) + 0*2 - 4*4) ≠ 0) ∧ True ∧ 3 - 2 = 1 := by decide
#print axioms item5

theorem item6 : unitDet (0, -1, -1, 3) ∧ unitDet (0, 1, -1, -4) ∧
  mul (mul (0, -1, -1, 3) (6, 18, 24, 6)) (0, 1, -1, -4) = (6,0,0,66) ∧ (0 : Int) < 6 ∧ (0 : Int) < 66 ∧ (66 : Int) % 6 = 0 ∧ (((0 : Int) + 6*6 - 18*24) ≠ 0 ∨ ((0 : Int) + 6*0 - 0*24) ≠ 0 ∨ ((0 : Int) + 18*0 - 0*6) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 66 + 1 = 67 := by decide
#print axioms item6

theorem item7 : det (14, 24, 8, 14) = 4 := by decide
#print axioms item7

theorem item8 : unitDet (-1, 0, 0, 1) ∧ unitDet (0, 1, -1, 0) ∧
  mul (mul (-1, 0, 0, 1) (0, 16, 64, 0)) (0, 1, -1, 0) = (16,0,0,64) ∧ (0 : Int) < 16 ∧ (0 : Int) < 64 ∧ (64 : Int) % 16 = 0 := by decide
#print axioms item8

theorem item9 : (((0 : Int) + 2*0 - 0*4) ≠ 0 ∨ ((0 : Int) + 2*8 - 4*4) ≠ 0 ∨ ((0 : Int) + 0*8 - 4*0) ≠ 0 ∨ ((0 : Int) + 2*2 - 0*0) ≠ 0 ∨ ((0 : Int) + 2*6 - 4*0) ≠ 0 ∨ ((0 : Int) + 0*6 - 4*2) ≠ 0 ∨ ((0 : Int) + 4*2 - 0*0) ≠ 0 ∨ ((0 : Int) + 4*6 - 8*0) ≠ 0 ∨ ((0 : Int) + 0*6 - 8*2) ≠ 0) ∧ (((0 : Int) + 2*0*6 - 2*8*2 - 0*4*6 + 0*8*0 + 4*4*2 - 4*0*0) = 0) ∧ 3 - 2 = 1 := by decide
#print axioms item9

theorem item10 : unitDet (0, -1, 1, -2) ∧ unitDet (-1, 2, 0, -1) ∧
  mul (mul (0, -1, 1, -2) (16, 8, 8, 16)) (-1, 2, 0, -1) = (8,0,0,24) ∧ (0 : Int) < 8 ∧ (0 : Int) < 24 ∧ (24 : Int) % 8 = 0 ∧ (((0 : Int) + 16*16 - 8*8) ≠ 0 ∨ ((0 : Int) + 16*0 - 0*8) ≠ 0 ∨ ((0 : Int) + 8*0 - 0*16) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 24 + 1 = 25 := by decide
#print axioms item10

theorem item11 : det (18, 6, 12, 4) = 0 := by decide
#print axioms item11

theorem item12 : unitDet (0, -1, 1, -1) ∧ unitDet (-1, 2, 2, -5) ∧
  mul (mul (0, -1, 1, -1) (30, 10, 50, 20)) (-1, 2, 2, -5) = (10,0,0,10) ∧ (0 : Int) < 10 ∧ (0 : Int) < 10 ∧ (10 : Int) % 10 = 0 := by decide
#print axioms item12

theorem item13 : (((0 : Int) + 2*4*2 - 2*2*8 - 2*6*2 + 2*2*16 + 2*6*8 - 2*4*16) ≠ 0) ∧ True ∧ 3 - 3 = 0 := by decide
#print axioms item13

theorem item14 : unitDet (0, -1, -1, 4) ∧ unitDet (0, 1, -1, -2) ∧
  mul (mul (0, -1, -1, 4) (16, 32, 16, 8)) (0, 1, -1, -2) = (8,0,0,48) ∧ (0 : Int) < 8 ∧ (0 : Int) < 48 ∧ (48 : Int) % 8 = 0 ∧ (((0 : Int) + 16*8 - 32*16) ≠ 0 ∨ ((0 : Int) + 16*0 - 0*16) ≠ 0 ∨ ((0 : Int) + 32*0 - 0*8) ≠ 0) ∧ True ∧ 3 - 2 = 1 ∧ 48 + 1 = 49 := by decide
#print axioms item14

theorem item15 : det (16, 20, 14, 18) = 8 := by decide
#print axioms item15

end SignatureChanged
