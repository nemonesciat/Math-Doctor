namespace EscapeMaps
def lookup (xs : List Nat) (i : Nat) : Nat := xs[i]?.getD 99
def f0 := lookup [2, 2, 3, 3]
def r0 := lookup [2, 2, 1, 0]
theorem graph0 : f0 3 = 3 ∧
    r0 (f0 0) < r0 0 ∧
    f0 0 ∈ ([2, 2, 2] : List Nat) ∧
    r0 (f0 1) < r0 1 ∧
    f0 1 ∈ ([2, 2, 2] : List Nat) ∧
    r0 (f0 2) < r0 2 ∧
    f0 2 ∈ ([3] : List Nat) ∧
    (3 : Nat) ∉ [2] ∧
    (2 : Nat) ∈ [2] := by decide
#print axioms graph0
def f1 := lookup [1, 2, 2, 2]
def r1 := lookup [2, 1, 0, 1]
theorem graph1 : f1 2 = 2 ∧
    r1 (f1 0) < r1 0 ∧
    f1 0 ∈ ([1, 0, 1] : List Nat) ∧
    r1 (f1 1) < r1 1 ∧
    f1 1 ∈ ([1, 1, 2] : List Nat) ∧
    r1 (f1 3) < r1 3 ∧
    f1 3 ∈ ([1, 2, 1] : List Nat) := by decide
#print axioms graph1
def f2 := lookup [1, 1, 0, 1]
def r2 := lookup [1, 0, 2, 1]
theorem graph2 : f2 1 = 1 ∧
    r2 (f2 0) < r2 0 ∧
    f2 0 ∈ ([1, 0, 2] : List Nat) ∧
    r2 (f2 2) < r2 2 ∧
    f2 2 ∈ ([0, 0, 0] : List Nat) ∧
    r2 (f2 3) < r2 3 ∧
    f2 3 ∈ ([1] : List Nat) ∧
    (1 : Nat) ∉ [3] ∧
    (3 : Nat) ∈ [3] := by decide
#print axioms graph2
def f3 := lookup [0, 0, 0, 0]
def r3 := lookup [0, 1, 1, 1]
theorem graph3 : f3 0 = 0 ∧
    r3 (f3 1) < r3 1 ∧
    f3 1 ∈ ([0, 0, 0] : List Nat) ∧
    r3 (f3 2) < r3 2 ∧
    f3 2 ∈ ([2, 0, 0] : List Nat) ∧
    r3 (f3 3) < r3 3 ∧
    f3 3 ∈ ([0, 0, 0] : List Nat) := by decide
#print axioms graph3
def f4 := lookup [2, 0, 2, 0]
def r4 := lookup [1, 2, 0, 2]
theorem graph4 : f4 2 = 2 ∧
    r4 (f4 0) < r4 0 ∧
    f4 0 ∈ ([1, 1, 2] : List Nat) ∧
    r4 (f4 1) < r4 1 ∧
    f4 1 ∈ ([1, 1, 0] : List Nat) ∧
    r4 (f4 3) < r4 3 ∧
    f4 3 ∈ ([1, 1, 0] : List Nat) := by decide
#print axioms graph4
def f5 := lookup [1, 1, 1, 1]
def r5 := lookup [1, 0, 1, 1]
theorem graph5 : f5 1 = 1 ∧
    r5 (f5 0) < r5 0 ∧
    f5 0 ∈ ([2, 2, 1] : List Nat) ∧
    r5 (f5 2) < r5 2 ∧
    f5 2 ∈ ([1, 1, 2] : List Nat) ∧
    r5 (f5 3) < r5 3 ∧
    f5 3 ∈ ([1] : List Nat) ∧
    (1 : Nat) ∉ [3] ∧
    (3 : Nat) ∈ [3] := by decide
#print axioms graph5
def f6 := lookup [0, 3, 1, 0]
def r6 := lookup [0, 2, 3, 1]
theorem graph6 : f6 0 = 0 ∧
    r6 (f6 1) < r6 1 ∧
    f6 1 ∈ ([3, 2, 1] : List Nat) ∧
    r6 (f6 2) < r6 2 ∧
    f6 2 ∈ ([2, 2, 1] : List Nat) ∧
    r6 (f6 3) < r6 3 ∧
    f6 3 ∈ ([0] : List Nat) ∧
    (0 : Nat) ∉ [3] ∧
    (3 : Nat) ∈ [3] := by decide
#print axioms graph6
def f7 := lookup [3, 0, 0, 3]
def r7 := lookup [1, 2, 2, 0]
theorem graph7 : f7 3 = 3 ∧
    r7 (f7 0) < r7 0 ∧
    f7 0 ∈ ([3] : List Nat) ∧
    r7 (f7 1) < r7 1 ∧
    f7 1 ∈ ([0, 0, 0] : List Nat) ∧
    r7 (f7 2) < r7 2 ∧
    f7 2 ∈ ([0, 0, 0] : List Nat) ∧
    (3 : Nat) ∉ [0] ∧
    (0 : Nat) ∈ [0] := by decide
#print axioms graph7
def f8 := lookup [1, 1, 0, 2]
def r8 := lookup [1, 0, 2, 3]
theorem graph8 : f8 1 = 1 ∧
    r8 (f8 0) < r8 0 ∧
    f8 0 ∈ ([1] : List Nat) ∧
    r8 (f8 2) < r8 2 ∧
    f8 2 ∈ ([0, 0, 0] : List Nat) ∧
    r8 (f8 3) < r8 3 ∧
    f8 3 ∈ ([2, 2, 3] : List Nat) ∧
    (1 : Nat) ∉ [0, 2] ∧
    (0 : Nat) ∈ [0, 2] ∧
    (2 : Nat) ∈ [0, 2] ∧
    (0 : Nat) ∈ [0, 2] := by decide
#print axioms graph8
def f9 := lookup [0, 2, 0, 2]
def r9 := lookup [0, 2, 1, 2]
theorem graph9 : f9 0 = 0 ∧
    r9 (f9 1) < r9 1 ∧
    f9 1 ∈ ([1, 1, 2] : List Nat) ∧
    r9 (f9 2) < r9 2 ∧
    f9 2 ∈ ([0] : List Nat) ∧
    r9 (f9 3) < r9 3 ∧
    f9 3 ∈ ([2, 2, 2] : List Nat) ∧
    (0 : Nat) ∉ [2] ∧
    (2 : Nat) ∈ [2] := by decide
#print axioms graph9
def f10 := lookup [2, 0, 3, 3]
def r10 := lookup [2, 3, 1, 0]
theorem graph10 : f10 3 = 3 ∧
    r10 (f10 0) < r10 0 ∧
    f10 0 ∈ ([2, 0, 2] : List Nat) ∧
    r10 (f10 1) < r10 1 ∧
    f10 1 ∈ ([1, 1, 0] : List Nat) ∧
    r10 (f10 2) < r10 2 ∧
    f10 2 ∈ ([3] : List Nat) ∧
    (3 : Nat) ∉ [2] ∧
    (2 : Nat) ∈ [2] := by decide
#print axioms graph10
def f11 := lookup [2, 0, 2, 0]
def r11 := lookup [1, 2, 0, 2]
theorem graph11 : f11 2 = 2 ∧
    r11 (f11 0) < r11 0 ∧
    f11 0 ∈ ([2] : List Nat) ∧
    r11 (f11 1) < r11 1 ∧
    f11 1 ∈ ([0, 0, 0] : List Nat) ∧
    r11 (f11 3) < r11 3 ∧
    f11 3 ∈ ([0, 0, 0] : List Nat) ∧
    (2 : Nat) ∉ [0] ∧
    (0 : Nat) ∈ [0] := by decide
#print axioms graph11
def f12 := lookup [0, 2, 0, 0]
def r12 := lookup [0, 2, 1, 1]
theorem graph12 : f12 0 = 0 ∧
    r12 (f12 1) < r12 1 ∧
    f12 1 ∈ ([2, 2, 2] : List Nat) ∧
    r12 (f12 2) < r12 2 ∧
    f12 2 ∈ ([0] : List Nat) ∧
    r12 (f12 3) < r12 3 ∧
    f12 3 ∈ ([2, 0, 0] : List Nat) ∧
    (0 : Nat) ∉ [2] ∧
    (2 : Nat) ∈ [2] := by decide
#print axioms graph12
def f13 := lookup [2, 2, 3, 3]
def r13 := lookup [2, 2, 1, 0]
theorem graph13 : f13 3 = 3 ∧
    r13 (f13 0) < r13 0 ∧
    f13 0 ∈ ([2, 2, 2] : List Nat) ∧
    r13 (f13 1) < r13 1 ∧
    f13 1 ∈ ([1, 2, 1] : List Nat) ∧
    r13 (f13 2) < r13 2 ∧
    f13 2 ∈ ([3] : List Nat) ∧
    (3 : Nat) ∉ [2] ∧
    (2 : Nat) ∈ [2] := by decide
#print axioms graph13
def f14 := lookup [2, 2, 2, 2]
def r14 := lookup [1, 1, 0, 1]
theorem graph14 : f14 2 = 2 ∧
    r14 (f14 0) < r14 0 ∧
    f14 0 ∈ ([1, 0, 2] : List Nat) ∧
    r14 (f14 1) < r14 1 ∧
    f14 1 ∈ ([1, 2, 1] : List Nat) ∧
    r14 (f14 3) < r14 3 ∧
    f14 3 ∈ ([2, 2, 2] : List Nat) := by decide
#print axioms graph14
def f15 := lookup [1, 1, 0, 0]
def r15 := lookup [1, 0, 2, 2]
theorem graph15 : f15 1 = 1 ∧
    r15 (f15 0) < r15 0 ∧
    f15 0 ∈ ([1, 0, 1] : List Nat) ∧
    r15 (f15 2) < r15 2 ∧
    f15 2 ∈ ([0, 0, 0] : List Nat) ∧
    r15 (f15 3) < r15 3 ∧
    f15 3 ∈ ([3, 0, 0] : List Nat) := by decide
#print axioms graph15
end EscapeMaps
