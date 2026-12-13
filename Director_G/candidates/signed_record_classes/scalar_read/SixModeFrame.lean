import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
A denominator-cleared, six-coordinate frame. The strong-induction theorem
assumes the requisite three-square completions. It proves the reduction of
all odd-numerator responses to a quadratic with a common intercept.
-/

namespace SixModeFrame

def FrameAt (D : ℕ) (g : ℕ → ℝ) : Prop :=
  ∀ a b c r s t : ℕ, a^2+b^2+c^2+r^2+s^2+t^2 = D^2 →
    g a+g b+g c+g r+g s+g t = 1

/-- In each odd residue class modulo six, transfer m²+1²+1² to the
same number of strictly smaller odd squares. -/
theorem smaller_triple (m : ℕ) (hm : m % 2 = 1) (h5 : 5 ≤ m) :
    ∃ a b c : ℕ, a % 2 = 1 ∧ b % 2 = 1 ∧ c % 2 = 1 ∧
      a < m ∧ b < m ∧ c < m ∧ a^2+b^2+c^2 = m^2+2 := by
  have cases6 : (∃ k, m = 6*k+5) ∨ (∃ k, m = 6*k+7) ∨ (∃ k, m = 6*k+9) := by
    by_cases r5 : m % 6 = 5
    · exact Or.inl ⟨m/6, by omega⟩
    · by_cases r1 : m % 6 = 1
      · exact Or.inr (Or.inl ⟨m/6-1, by omega⟩)
      · exact Or.inr (Or.inr ⟨m/6-1, by omega⟩)
  rcases cases6 with ⟨k, rfl⟩ | ⟨k, rfl⟩ | ⟨k, rfl⟩
  · refine ⟨2*k+3, 4*k+3, 4*k+3, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> first | omega | ring
  · refine ⟨2*k+1, 4*k+5, 4*k+5, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> first | omega | ring
  · refine ⟨2*k+3, 4*k+5, 4*k+7, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> first | omega | ring

/-- For a dyadic unit denominator D ≥ 4 the completion premise is the
positive number D²−m²−2 being a sum of three squares (it is 5 mod 8).
Only that number-theoretic premise is assumed in the induction. -/
theorem odd_grid_quadratic (D : ℕ) (g : ℕ → ℝ) (frame : FrameAt D g)
    (complete : ∀ m : ℕ, m < D → m % 2 = 1 → 5 ≤ m →
      ∃ r s t : ℕ, m^2+2+r^2+s^2+t^2=D^2)
    (A B : ℝ) (one : g 1=A+B) (three : g 3=9*A+B) :
    ∀ m : ℕ, m < D → m % 2 = 1 → g m=A*(m:ℝ)^2+B := by
  intro m
  induction m using Nat.strong_induction_on with
  | h m ih =>
    intro hD odd
    by_cases h5 : 5 ≤ m
    · obtain ⟨a,b,c,oa,ob,oc,ha,hb,hc,squares⟩ := smaller_triple m odd h5
      obtain ⟨r,s,t,rest⟩ := complete m hD odd h5
      have source := frame m 1 1 r s t (by simpa only [one_pow] using rest)
      have dest := frame a b c r s t (by rw [squares]; exact rest)
      have change : g m+2*g 1 = g a+g b+g c := by linarith
      have castSquares : (a:ℝ)^2+(b:ℝ)^2+(c:ℝ)^2=(m:ℝ)^2+2 := by exact_mod_cast squares
      rw [one, ih a ha (lt_trans ha hD) oa, ih b hb (lt_trans hb hD) ob,
        ih c hc (lt_trans hc hD) oc] at change
      linarith [congrArg (fun z : ℝ => A*z) castSquares]
    · have ends : m=1 ∨ m=3 := by omega
      rcases ends with rfl | rfl
      · simpa using one
      · simpa using three.trans (by ring)

end SixModeFrame
