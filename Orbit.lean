/- Readings have already been pulled back to the original coordinates. -/
namespace Orbit
def majority (a b c : Nat) := if b = c then b else a
def gate (a b c : Nat) (support : Nat → Bool) :=
  if b = c ∧ support b then b else a

theorem correct (a b c y : Nat)
    (h : (a = y ∧ b = y) ∨ (a = y ∧ c = y) ∨ (b = y ∧ c = y)) :
    majority a b c = y := by unfold majority; grind

theorem preserve (a b c y : Nat) (s : Nat → Bool)
    (ha : a = y) (h : b = y ∨ c = y) : gate a b c s = y := by
  unfold gate
  grind

theorem repair (a b c y : Nat) (s : Nat → Bool)
    (hb : b = y) (hc : c = y) (hs : s y = true) : gate a b c s = y := by
  simp [gate, hb, hc, hs]

theorem twoImpossible :
    ¬ ∃ d : Fin 7 → Fin 7 → Fin 7, ∀ a b y, a = y ∨ b = y → d a b = y := by
  rintro ⟨d, h⟩
  have h0 := h 0 1 0 (.inl rfl)
  have h1 := h 0 1 1 (.inr rfl)
  exact (by decide : (0 : Fin 7) ≠ 1) (h0.symm.trans h1)

#print axioms correct
#print axioms preserve
#print axioms repair
#print axioms twoImpossible
end Orbit
