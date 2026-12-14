import ConeRows
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

namespace ConeTerms
open ConeRows Finset
noncomputable section

def c (p a j : ℕ) : ℝ :=
  (2*(a:ℝ)/(D:ℝ))^(p+2*j) / ((fact j:ℝ) * fact (p+j-1))

def M (p a i j : ℕ) : ℝ := c p a j / (↑(p+i+j) : ℝ)

def W (w : List ℕ) (i : ℕ) : ℝ := (weight w i : ℝ)
def val (x : ℕ × ℕ) : ℝ := (x.1:ℝ) / (x.2:ℝ)
def allowance (p a N : ℕ) : ℝ := M p a 0 N * (2*scale:ℝ)

theorem fact_pos (j : ℕ) : 0 < fact j := by
  induction j with
  | zero => exact Nat.one_pos
  | succ j ih => exact Nat.mul_pos (Nat.succ_pos j) ih

theorem dpos : 0 < D := by decide
theorem spos : 0 < scale := by decide

theorem cpos {p a : ℕ} (ha : 0 < a) (j : ℕ) : 0 < c p a j := by
  have := fact_pos j
  have := fact_pos (p+j-1)
  have := dpos
  unfold c
  positivity

theorem val_add {x y : ℕ × ℕ} (hx : 0 < x.2) (hy : 0 < y.2) :
    val (add x y) = val x + val y := by
  have h1 : (0:ℝ) < x.2 := by exact_mod_cast hx
  have h2 : (0:ℝ) < y.2 := by exact_mod_cast hy
  simp only [val,add,Nat.cast_add,Nat.cast_mul]
  field_simp

theorem term_pos {p : ℕ} (hp : 0 < p) (i a j u : ℕ) :
    0 < (term p i a j u).2 := by
  exact Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (Nat.pow_pos dpos) (fact_pos j))
    (fact_pos _)) (by omega)

theorem val_term (p i a j u : ℕ) :
    val (term p i a j u) = M p a i j * (u:ℝ) := by
  simp only [val,term,M,c,Nat.cast_pow,Nat.cast_mul,Nat.cast_ofNat,
    div_pow,div_eq_mul_inv,mul_inv_rev]
  ring

theorem sum_pos {f : ℕ → ℕ × ℕ} (hf : ∀ j, 0 < (f j).2) (n : ℕ) :
    0 < (tally f n).2 := by
  induction n with
  | zero => exact Nat.one_pos
  | succ n ih => exact Nat.mul_pos ih (hf n)

theorem val_sum {f : ℕ → ℕ × ℕ} (hf : ∀ j, 0 < (f j).2) (n : ℕ) :
    val (tally f n) = ∑ j ∈ range n, val (f j) := by
  induction n with
  | zero => simp [tally,val]
  | succ n ih =>
    rw [tally,val_add (sum_pos hf n) (hf n),ih,sum_range_succ]

theorem val_total {p : ℕ} (hp : 0 < p) (i a : ℕ) (w : List ℕ) :
    val (total p i a w) = ∑ j ∈ range w.length, M p a i j * W w j := by
  unfold total
  rw [val_sum (fun j => term_pos hp i a j (weight w j))]
  simp only [val_term,W]

theorem lower_add {a : ℕ × ℕ} {n : ℕ} (ha : 0 < a.2) (hb : a.1 + a.2 ≤ n * a.2) :
    val a + 1 ≤ (n:ℝ) := by
  have hd : (0:ℝ) < a.2 := by exact_mod_cast ha
  apply le_of_mul_le_mul_right _ hd
  unfold val
  rw [add_mul, div_mul_cancel₀ _ hd.ne',one_mul]
  exact_mod_cast hb

theorem upper_cmp {a : ℕ × ℕ} {n : ℕ} (ha : 0 < a.2) (hb : n * a.2 < a.1) :
    (n:ℝ) < val a := by
  have hd : (0:ℝ) < a.2 := by exact_mod_cast ha
  apply (lt_div_iff₀ hd).mpr
  exact_mod_cast hb

theorem accepted {h a : ℕ} {w : List ℕ} (ok : passes h a w = true) :
    0 < h ∧ 2 < a ∧ a+2 < 2*D ∧ w.length = 18 ∧
    ∀ i < w.length, 0 < W w i ∧ W w i ≤ (scale:ℝ) ∧
      (∑ j ∈ range w.length, M (2*h) (a-2) i j * W w j) +
          allowance (2*h) (a-2) w.length + 1 ≤ W w i ∧
      W w i < (∑ j ∈ range w.length, M (2*h) (a+2) i j * W w j) := by
  simp only [passes,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range] at ok
  obtain ⟨⟨hh,ha,hb,hl,_⟩,hw⟩ := ok
  have hp : 0 < 2*h := by omega
  refine ⟨hh,ha,hb,hl,?_⟩
  intro i hi
  have hr := hw i hi
  simp only [row,decide_eq_true_eq] at hr
  obtain ⟨h1,h2,h3,h4,h5,h6⟩ := hr
  refine ⟨by unfold W; exact_mod_cast h1, by unfold W; exact_mod_cast h2, ?_, ?_⟩
  · have l := lower_add h3 h5
    have hp1 : 0 < (total (2*h) i (a-2) w).2 :=
      sum_pos (fun j => term_pos hp i (a-2) j (weight w j)) w.length
    rw [val_add hp1 (term_pos hp _ _ _ _), val_total hp,val_term] at l
    simpa only [Nat.cast_mul,Nat.cast_ofNat] using l
  · have u := upper_cmp h4 h6
    rw [val_total hp] at u
    exact u

#print axioms val_term
#print axioms val_total
#print axioms accepted

end
end ConeTerms
