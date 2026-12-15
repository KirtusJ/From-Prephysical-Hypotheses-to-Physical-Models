import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Algebra underlying the path through an intermediate site. The
reference sign and the error inequality come from the analytic estimates.
All four entries are tested at the same site. -/
namespace ShellGraph

noncomputable def minor (a b c d : ℝ) := a*d - b*c

theorem bilinear (a b c d x y z w : ℝ) :
    minor (a+x) (b+y) (c+z) (d+w) =
    minor a b c d + minor x y c d + minor a b z w + minor x y z w := by
  unfold minor
  ring

/-- After integration by parts, the mixed second partials cancel. -/
theorem divergence (f f₂ f₃ g₂ g₃ g₂₃ g₃₂ h h₂ h₃ : ℝ) (hg : g₂₃ = g₃₂) :
    (h₂*f*g₃ + h*f₂*g₃ + h*f*g₃₂) -
    (h₃*f*g₂ + h*f₃*g₂ + h*f*g₂₃) =
    h*minor f₂ f₃ g₂ g₃ + f*minor h₂ h₃ g₂ g₃ := by
  rw [hg]
  unfold minor
  ring

theorem reference {r a : ℝ} (ha : 0 < a) (hr : 0 < r) :
    0 < minor (a/r^4) 0 0 (a/r^4) := by
  simp only [minor,mul_zero,sub_zero]
  positivity

theorem wins {baseline J cost r : ℝ}
    (b : 1 ≤ baseline*r^5) (h : 0 ≤ cost) (l : cost ≤ 1/2)
    (error : (baseline-J)*r^5 ≤ cost + cost^2) (hr : 0 < r) : 0 < J := by
  by_contra! bad
  have aux : J*r^5 ≤ 0 := mul_nonpos_of_nonpos_of_nonneg bad (by positivity)
  nlinarith [mul_nonneg h (sub_nonneg.mpr l)]

variable {X : Type*}

/-- The observation functional already includes the spatial cutoff
and can be defined on its patch. Only its value on zero is required. -/
theorem both (a b c d : X → ℝ) (I : (X → ℝ) → ℝ) (h0 : I (fun _ => 0)=0)
    (pos : 0 < I (fun x => minor (a x) (b x) (c x) (d x))) :
    ∃ x, (a x ≠ 0 ∨ b x ≠ 0) ∧ (c x ≠ 0 ∨ d x ≠ 0) := by
  by_contra h
  have vanish : (fun x => minor (a x) (b x) (c x) (d x)) = fun _ => 0 := by
    funext x
    by_cases ha : a x ≠ 0 ∨ b x ≠ 0
    · have hc : c x = 0 := by
        by_contra hn
        exact h ⟨x,ha,.inl hn⟩
      have hd : d x = 0 := by
        by_contra hn
        exact h ⟨x,ha,.inr hn⟩
      simp [minor,hc,hd]
    push_neg at ha
    simp [minor,ha.1,ha.2]
  rw [vanish,h0] at pos
  exact lt_irrefl _ pos

#print axioms bilinear
#print axioms divergence
#print axioms reference
#print axioms wins
#print axioms both
end ShellGraph
