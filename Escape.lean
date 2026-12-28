/- A ranking certificate for deterministic correction and a closed-set obstruction. -/
namespace Escape
variable {S : Type}
def walk (f : S → S) (x : S) : Nat → S
  | 0 => x
  | n+1 => f (walk f x n)

theorem reaches (f : S → S) (g : S) (r : S → Nat)
    (fixed : f g = g) (drops : ∀ x, x ≠ g → r (f x) < r x)
    (x : S) (n : Nat) (enough : r x ≤ n) : walk f x n = g := by
  have step : ∀ k, walk f x k ≠ g → r (walk f x k) + k ≤ r x := by
    intro k
    induction k with
    | zero => simp [walk]
    | succ k ih =>
      intro h
      have prev : walk f x k ≠ g := by
        intro he
        exact h (by rw [walk, he, fixed])
      have old := ih prev
      have dec := drops _ prev
      rw [walk]
      omega
  by_cases h : walk f x n = g
  · exact h
  have bound := step _ h
  have more := drops _ h
  omega

/-- Even history-dependent choices cannot escape a closed region. -/
theorem trapped (edge : S → S → Prop) (inside : S → Prop)
    (closed : ∀ x y, inside x → edge x y → inside y)
    (g : S) (outside : ¬inside g) (path : Nat → S)
    (valid : ∀ k, edge (path k) (path (k+1)))
    (start : inside (path 0)) (n : Nat) : path n ≠ g := by
  have h : inside (path n) := by
    induction n with
    | zero => exact start
    | succ k ih => exact closed _ _ ih (valid k)
  intro eq
  exact outside (eq ▸ h)

#print axioms reaches
#print axioms trapped
end Escape
