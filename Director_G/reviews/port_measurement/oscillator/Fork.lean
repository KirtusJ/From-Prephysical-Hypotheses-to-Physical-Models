import Mathlib

namespace Autonomous
open Finset
variable {V M : Type} [Fintype V] [AddCommGroup M] [Module ℂ M]

/-- Conjugating a scalar walk by vertex frames gives the labelled walk. -/
theorem frames (g : V → M ≃ₗ[ℂ] M) (a : V → V → ℂ) (x : V → M) (v : V) :
    ∑ u, a v u • g v ((g u).symm (g u (x u))) =
      g v (∑ u, a v u • x u) := by simp [map_sum]

/-- Two independent local records can be written in either order. -/
theorem square {G : Type} [Group G] (a b g : G) (h : Commute a b) :
    a * (b * g) = b * (a * g) := by rw [← mul_assoc, h.eq, mul_assoc]

/-- With signs ordered ++,+-,-+,--, either unfinished side contributes zero. -/
def corr (p q r s : ℝ) := p-q-r+s
theorem allTrials (a b c d x y z t w u v f : ℝ) :
    corr (w*a+u*x+v*z+f) (w*b+u*x+v*t+f)
         (w*c+u*y+v*z+f) (w*d+u*y+v*t+f) = w * corr a b c d := by
  unfold corr
  ring

theorem ramp (s e : ℝ) (he : e ≤ 121 / 196608)
    (hs : 2022508 / 1000000 - 51 / 10 * e ≤ s) :
    4135668259 / 2048000000 ≤ s := by linarith

theorem window (p s f : ℝ) (hf : 0 ≤ f)
    (h : f ≤ 649935080371927 / 7036874417766400)
    (hp : 1-f^2 ≤ p) (hs : 4135668259 / 2048000000 ≤ s) :
    2.0021428 < p*s := by
  have hl : 0.991469384 ≤ p := by
    have ht := pow_le_pow_left₀ hf h 2
    linarith
  have hm := mul_le_mul hl hs (by norm_num) (by linarith)
  linarith

/-- Energy conservation and a degree bound obstruct completion. -/
theorem trap (ready start bare score : ℝ) (he : bare + 6*start = 6)
    (hb : bare ≤ 4) (hp : ready+start ≤ 1) (hn : 0 ≤ ready)
    (hs : score ≤ 2.53) : ready * score < 1.687 := by
  have h : ready ≤ 2/3 := by linarith
  have hm := mul_le_mul_of_nonneg_left hs hn
  linarith

/-- A uniform history on a finite square clears the threshold at size 512. -/
theorem stationary (s : ℝ) (hs : 4135668259 / 2048000000 ≤ s) :
    2 < (510^2 / (512^2 + 10)) * s := by linarith

/-- A point component with a large start overlap prevents completion at every time. -/
theorem edgeAtom (tail weight amplitude p : ℝ) (ht : tail ≤ 1/8)
    (hw : 0 ≤ weight) (hn : weight * (1+tail) = 1)
    (ha : weight - (1-weight) ≤ amplitude)
    (hp : p + amplitude^2 ≤ 1) : p ≤ 32 / 81 := by
  have h : 8/9 ≤ weight := by nlinarith
  have h2 : 7/9 ≤ amplitude := by linarith
  nlinarith

noncomputable def addSite (x : ℝ) : ℝ := 1/(4-x)

theorem siteOrder {x y : ℝ} (h : x ≤ y) (hy : y ≤ 1) :
    addSite x ≤ addSite y ∧ addSite y ≤ 1 := by
  unfold addSite
  constructor
  · exact one_div_le_one_div_of_le (by linarith) (by linarith)
  · rw [div_le_iff₀ (by linarith : 0 < 4-y)]
    linarith

theorem iterateOrder (n : ℕ) (x y : ℝ) (h : x ≤ y) (hy : y ≤ 1) :
    addSite^[n] x ≤ addSite^[n] y ∧ addSite^[n] y ≤ 1 := by
  induction n with
  | zero => exact ⟨h,hy⟩
  | succ n ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
    exact siteOrder ih.1 ih.2

theorem threshold (x : ℝ) (hx : 0 ≤ x) (hy : x ≤ 1) :
    413403 / 110771 ≤ 4 - addSite^[9] x ∧
    4 - addSite^[9] x ≤ 564719 / 151316 := by
  have h := (iterateOrder 9 0 x hx hy).1
  have g := (iterateOrder 9 x 1 hy le_rfl).1
  have e : 4 - addSite^[9] 0 = 564719 / 151316 := by
    norm_num [Function.iterate_succ_apply',addSite]
  have f : 4 - addSite^[9] 1 = 413403 / 110771 := by
    norm_num [Function.iterate_succ_apply',addSite]
  constructor <;> linarith

#print axioms edgeAtom
#print axioms siteOrder
#print axioms iterateOrder
#print axioms threshold
#print axioms frames
#print axioms square
#print axioms allTrials
#print axioms ramp
#print axioms window
#print axioms trap
#print axioms stationary
end Autonomous
