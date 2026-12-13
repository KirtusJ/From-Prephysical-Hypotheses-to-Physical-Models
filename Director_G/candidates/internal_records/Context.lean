import Mathlib

namespace ContextBound

/- Here words run newest first. f w counts visits on the chosen orbit.
   On words of other lengths extend f by zero. -/
theorem uniformCounts (f : List Bool → ℕ)
    (paired : ∀ u, f (false :: u) = f (true :: u))
    (flow : ∀ u, f (false :: u) + f (true :: u) =
                     f (u ++ [false]) + f (u ++ [true]))
    (x y : List Bool) (hxy : x.length = y.length)
    (top : ∀ z, f z ≤ f x) : f y = f x := by
  have descend (a : Bool) (u : List Bool) (h : f (a :: u) = f x)
      (b : Bool) : f (u ++ [b]) = f x := by
    have h1 := paired u
    have h2 := flow u
    have l := top (u ++ [false])
    have r := top (u ++ [true])
    cases a <;> cases b <;> omega
  have flush (u v w : List Bool) (h : u.length = v.length)
      (hx : f (u ++ w) = f x) : f (w ++ v) = f x := by
    induction u generalizing v w with
    | nil =>
      have e : v = [] := List.length_eq_zero_iff.mp h.symm
      subst v
      simpa using hx
    | cons a u ih =>
      cases v with
      | nil => simp at h
      | cons b v =>
        simp only [List.length_cons, Nat.succ.injEq] at h
        have hh := descend a (u ++ w) hx b
        rw [List.append_assoc] at hh
        simpa using ih v (w ++ [b]) h hh
  simpa using flush x y [] hxy (by simp)

theorem support (words contexts visits : ℕ)
    (hin : visits ≤ contexts)
    (noFull : words * visits ≠ words * contexts) :
    words * visits ≤ words * (contexts - 1) := by
  have lt : visits < contexts := lt_of_le_of_ne hin
    (fun e => noFull (congrArg (words * ·) e))
  exact Nat.mul_le_mul_left _ (by omega)

/- Execute A-controlled flip of b, (b AND B)-controlled flip of t,
   then both again. A and B summarize disjoint sets of controls. -/
def half (A B b t : Bool) : Bool × Bool :=
  (b ^^ A, t ^^ ((b ^^ A) && B))

theorem borrow (A B b t : Bool) :
    half A B (half A B b t).1 (half A B b t).2 =
      (b, t ^^ (A && B)) := by
  cases A <;> cases B <;> cases b <;> cases t <;> decide

#print axioms uniformCounts
#print axioms support
#print axioms borrow
end ContextBound
