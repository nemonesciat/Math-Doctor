/- Each operation supplies an answer or abstains, independently of the draft.
   Include missing answers in A if needed. -/
namespace MathDoctor.Coverage
variable {Q A T : Type}
def run (op : T → Q → Option A) (q : Q) (draft : A) : List T → A
  | [] => draft
  | t :: ts => run op q ((op t q).getD draft) ts

def Covers (op : T → Q → Option A) (q : Q) (ts : List T) :=
  ∃ t ∈ ts, ∃ a, op t q = some a

variable (good : Q → A → Prop) (op : T → Q → Option A)
    (sound : ∀ t q a, op t q = some a → good q a)
include sound

theorem exact (q : Q) (ts : List T) (d : A) :
    good q (run op q d ts) ↔ good q d ∨ Covers op q ts := by
  induction ts generalizing d with
  | nil => simp [run, Covers]
  | cons t ts ih =>
    rw [run, ih]
    have step : good q ((op t q).getD d) ↔ good q d ∨ ∃ a, op t q = some a := by
      cases h : op t q with
      | none => simp
      | some a => simp [sound t q a h]
    rw [step]
    simp only [Covers, List.mem_cons]
    grind

theorem monotone (q : Q) (d : A) (s t : List T)
    (sub : ∀ x ∈ s, x ∈ t) (h : good q (run op q d s)) :
    good q (run op q d t) := by
  rw [exact good op sound] at h ⊢
  rcases h with h | ⟨x,hx,a,ha⟩
  · exact Or.inl h
  · exact Or.inr ⟨x,sub x hx,a,ha⟩

theorem complete_iff_cover (d : Q → A) (ts : List T) :
    (∀ q, good q (run op q (d q) ts)) ↔
    (∀ q, ¬good q (d q) → Covers op q ts) := by
  simp only [exact good op sound]
  grind

#print axioms exact
#print axioms monotone
#print axioms complete_iff_cover
end MathDoctor.Coverage
