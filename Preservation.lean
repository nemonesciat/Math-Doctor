/- Pilot D. The checker must be sound for the original problem, not merely
for a nearby one. This file proves a conditional statement about selection. -/
namespace MathDoctor
variable {Q A : Type}

def select (verify : Q → A → Bool) (q : Q) (draft proposal : A) : A :=
  if verify q proposal then proposal else draft

theorem repair_iff (correct : Q → A → Prop) (verify : Q → A → Bool)
    (sound : ∀ q a, verify q a = true → correct q a)
    (q : Q) (draft proposal : A) :
    correct q (select verify q draft proposal) ↔
      correct q draft ∨ verify q proposal = true := by
  unfold select
  by_cases h : verify q proposal = true
  · simp [h, sound q proposal h]
  · simp [h]

/-- Where a correct answer always exists, preserving every possible correct
draft is equivalent to soundness of the acceptance test. -/
theorem preservation_iff_sound (correct : Q → A → Prop) (verify : Q → A → Bool)
    (existsGood : ∀ q, ∃ a, correct q a) :
    (∀ q draft proposal, correct q draft → correct q (select verify q draft proposal)) ↔
    (∀ q a, verify q a = true → correct q a) := by
  constructor
  · intro keep q a ha
    obtain ⟨d, hd⟩ := existsGood q
    simpa [select, ha] using keep q d a hd
  · intro sound q draft proposal good
    exact (repair_iff correct verify sound q draft proposal).mpr (Or.inl good)

-- A correct check on the wrong question can still destroy a good draft.
example : select (fun _ a => a == 2) (1 : Nat) 1 2 ≠ 1 := by decide
#print axioms repair_iff
#print axioms preservation_iff_sound
end MathDoctor
