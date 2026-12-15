import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace RingsCone

/- Optimal exterior cone bound with variable wall masses. -/

theorem first {a u c : ℝ} (hc : 0 < c) (ha : 0 < 1+a*u)
    (h : a*u < (1-c)/c) : c < 1/(1+a*u) := by
  rw [lt_div_iff₀ ha]
  rw [lt_div_iff₀ hc] at h
  linarith

theorem greatest {D a u c beta : ℝ} (hd : 0 < D)
    (hc : 0 < c) (ha : 0 < 1+a*u)
    (h : a*u < (1-c)/c) (h2 : u < beta/(c*D)) (hu : u < 1) :
    c*D-beta < D*(1-u)/(1+a*u) := by
  have e := first hc ha h
  rw [lt_div_iff₀ (mul_pos hc hd)] at h2
  have t := mul_lt_mul_of_pos_right e (mul_pos hd (sub_pos.mpr hu))
  calc
    _ < c*(D*(1-u)) := by linarith
    _ < (1/(1+a*u))*(D*(1-u)) := t
    _ = _ := by field_simp

theorem construct {D a u : ℝ} (hd : 0 < D) (ha : 0 < a)
    (hu : 0 < u) (hu' : u < 1) :
    let c := 1/(1+2*a*u)
    let beta := c*D*(1+u)/2
    0 < c ∧ c < 1 ∧ 0 < beta ∧ beta < c*D ∧
    a*u < (1-c)/c ∧ u < beta/(c*D) := by
  have hau := mul_pos ha hu
  have he : 1 < 1+2*a*u := by linarith
  have hf : 0 < 1+2*a*u := by linarith
  intro c beta
  have hc : 0 < c := div_pos one_pos hf
  have hp : 0 < c*D := mul_pos hc hd
  refine ⟨hc, ?_, ?_, ?_, ?_, ?_⟩
  · dsimp [c]; rw [div_lt_iff₀ hf]; linarith
  · dsimp [beta]; exact div_pos (mul_pos hp (by linarith)) (by norm_num)
  · dsimp [beta]; linarith [mul_lt_mul_of_pos_left hu' hp]
  · rw [lt_div_iff₀ hc]
    have e : (1+2*a*u)*c=1 := by dsimp [c]; field_simp
    linarith [mul_pos hau hc]
  · dsimp [beta]
    rw [lt_div_iff₀ hp]
    linarith [mul_lt_mul_of_pos_left hu' hp]

theorem ratio {outer u e : ℝ} (hol : e < 1)
    (h : outer < e*(1-u)) (ho : 0 < outer) (he : 0 < e) :
    u < 1 ∧ outer < 1-u := by
  have p := lt_trans ho h
  have q : 0 < 1-u := pos_of_mul_pos_right p he.le
  exact ⟨by linarith, lt_trans h (mul_lt_of_lt_one_left q hol)⟩

#print axioms first
#print axioms greatest
#print axioms construct
#print axioms ratio
end RingsCone
