import RouteMixture
import Mathlib.Order.Filter.AtTopBot.Basic
import Mathlib.Data.Finset.Lattice.Fold

namespace Tagged
open Filter Finset
noncomputable section
set_option maxHeartbeats 800000
variable {A ι : Type} [CommSemiring A] [Fintype ι]

def mark (a : A) : A →+ A where
  toFun v := a*v
  map_zero' := mul_zero _
  map_add' _ _ := mul_add _ _ _

/-- One common scaled reading per raw entry at each of two stages.
    Each equality below is a comparison in a single finite experiment.
    The relevant entries were produced by the indicated gates and copies.
    A function on absent entries can be filled in arbitrarily. -/
structure Panel (s t : A) (u : ι → A) (p : ι → ℝ) (R : Finset A)
    (before after : A → ℝ) : Prop where
  zero : before 0 = 0
  root : ∀ i, before (u i) = p i
  pos : ∀ i v, v ∈ R → 0 ≤ before (u i*v)
  split : ∀ i v, v ∈ R → after (u i*v) + after (u i*v) = before (u i*v)
  set_t : ∀ i v, v ∈ R → after (t*(u i*v)) + after (t*(u i*v)) = before (u i*v)
  set_s : ∀ i v, v ∈ R → after (s*(u i*v)) + after (s*(u i*v)) = before (u i*v)
  hold : ∀ i v, v ∈ R → after (u i*v+s*(u i*v)) = before (u i*v)
  pair : ∀ i v w, v ∈ R → w ∈ R →
    after (u i*v+u i*w) + after (u i*v+t*(u i*w)) = before (u i*v)+before (u i*w)

variable {t s : A} {u : ι → A} {p : ι → ℝ}

omit [CommSemiring A] in
theorem requested (v : A) : ∀ᶠ R : Finset A in atTop, v ∈ R := by
  filter_upwards [eventually_ge_atTop ({v} : Finset A)] with R h
  exact h (mem_singleton_self v)

omit [Fintype ι] in
theorem to_tests {b a : Finset A → A → ℝ} (H : ∀ R, Panel s t u p R (b R) (a R)) (i : ι) :
    Tests atTop (mark t) (mark s) 1 (p i) (fun R v => b R (u i*v)) := by
  constructor
  · exact Eventually.of_forall fun R => by rw [mul_zero,(H R).zero]
  · exact Eventually.of_forall fun R => by rw [mul_one,(H R).root]
  · intro v
    filter_upwards [requested v] with R h
    exact (H R).pos i v h
  · intro v
    filter_upwards [requested v, requested (t*v)] with R h h'
    have C := (H R).set_t i v h
    rw [mul_left_comm] at C
    change b R (u i*(t*v)) = _
    linarith [(H R).split i _ h']
  · intro v
    filter_upwards [requested v, requested (s*v)] with R h h'
    have C := (H R).set_s i v h
    rw [mul_left_comm] at C
    change b R (u i*(s*v)) = _
    linarith [(H R).split i _ h']
  · intro v w
    filter_upwards [requested v,requested w,requested (v+w),requested (v+t*w)] with R hv hw h1 h2
    have P := (H R).pair i v w hv hw
    rw [mul_left_comm t,← mul_add,← mul_add] at P
    change b R (u i*(v+w)) + b R (u i*(v+t*w)) = _
    linarith only [P, (H R).split i _ h1,(H R).split i _ h2]
  · intro v
    filter_upwards [requested v,requested (v+s*v)] with R hv h1
    have P := (H R).hold i v hv
    rw [mul_left_comm s,← mul_add] at P
    change b R (u i*(v+s*v)) = _
    linarith only [P,(H R).split i _ h1]

theorem finite_panels {n x y : ι → ℝ} {d : ℝ}
    (expr : ∀ i, Read (mark t) (mark s) 1 (u i) (n i) (x i) (y i))
    (pr : ∑ i, p i = 1) (cn : ∑ i, n i = d)
    (sq : ∑ i, ((x i)^2 + (y i)^2) = d)
    (available : ∀ R, ∃ b a, Panel s t u p R b a) :
    ∃ w : ℝ, 0 ≤ w ∧ w ≤ 1 ∧ Form p n x y d w := by
  classical
  choose b a H using available
  let h : ι → Finset A → A → ℝ := fun i R v => b R (u i*v)
  have B : Bank atTop (mark t) (mark s) 1 u p n x y d h := by
    refine ⟨expr,pr,cn,sq,to_tests H,?_,?_⟩
    · intro i j
      exact Eventually.of_forall fun R => by simp only [h,mul_comm (u i) (u j)]
    · intro i j
      apply Eventually.of_forall
      intro R
      change b R (u i*(u j+t*u j)) = b R (u j*(u i+t*u i))
      congr 1
      ring
  exact count_or_wave B

#print axioms to_tests
#print axioms finite_panels
end
end Tagged
