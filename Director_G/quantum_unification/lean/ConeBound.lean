import ConeTerms
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/- A certificate for every finite compression of the scaling-limit matrix.
   Row tests include an analytic bound on every omitted coefficient. -/
namespace ConeBound
open ConeRows ConeTerms Finset
noncomputable section

theorem recurrence (p a j : ℕ) (hp : 0 < p) :
    c p a (j+1) * (((j:ℝ)+1)*(p+j)) = c p a j * (2*(a:ℝ)/D)^2 := by
  have he : p+(j+1)-1 = (p+j-1)+1 := by omega
  have he' : p+2*(j+1) = p+2*j+2 := by omega
  have h : ((p+j-1+1:ℕ):ℝ) = (p:ℝ)+j := by
    rw [show p+j-1+1 = p+j by omega,Nat.cast_add]
  have f := fact_pos j
  have g := fact_pos (p+j-1)
  have d := dpos
  have h₀ : 0 < (p:ℝ)+j := by positivity
  have step (t : ℕ) : fact (t+1) = (t+1)*fact t := by rw [fact]
  unfold c
  rw [he,he',pow_add,step j,step (p+j-1), Nat.cast_mul, Nat.cast_mul, h,
      Nat.cast_add (R:=ℝ) j,Nat.cast_one]
  field_simp
  ring

theorem halving {p a : ℕ} (hp : 0 < p) (ha : 0 < a) (hb : a < 2*D)
    {j : ℕ} (hj : 18 ≤ j) :
    2 * c p a (j+1) ≤ c p a j := by
  have d : (0:ℝ) < D := by exact_mod_cast dpos
  have hc : 2*(a:ℝ)/D ≤ 4 := by
    apply (div_le_iff₀ d).mpr
    have t : (a:ℝ) < 2*D := by exact_mod_cast hb
    linarith
  have sq : (2*(a:ℝ)/D)^2 ≤ 16 := by
    have h : 0 ≤ 2*(a:ℝ)/D := by positivity
    nlinarith
  have h₁ : (19:ℝ) ≤ (j:ℝ)+1 := by exact_mod_cast (show 19 ≤ j+1 by omega)
  have h₂ : (19:ℝ) ≤ (p:ℝ)+j := by exact_mod_cast (show 19 ≤ p+j by omega)
  have h₃ := mul_le_mul h₁ h₂ (by norm_num) (by positivity)
  have cp := cpos (p:=p) ha j
  have cp' := cpos (p:=p) ha (j+1)
  linarith only [mul_le_mul_of_nonneg_left h₃ cp'.le, recurrence p a j hp,
                 mul_le_mul_of_nonneg_left sq cp.le,cp]

theorem mpos {p a : ℕ} (hp : 0 < p) (ha : 0 < a) (i j : ℕ) : 0 < M p a i j :=
  div_pos (cpos ha _) (by exact_mod_cast (show 0 < p+i+j by omega))

theorem mdecr {p a : ℕ} (hp : 0 < p) (ha : 0 < a) (i k j : ℕ) (hi : k ≤ i) :
    M p a i j ≤ M p a k j :=
  div_le_div_of_nonneg_left (cpos ha j).le
    (by exact_mod_cast (show 0 < p+k+j by omega))
    (by exact_mod_cast (show p+k+j ≤ p+i+j by omega))

theorem budget {p a : ℕ} (hp : 0 < p) (ha : 0 < a) (hb : a < 2*D) (i : ℕ)
    {j : ℕ} (hj : 18 ≤ j) {u : ℝ} (hu : 0 ≤ u) (hw : u ≤ scale) :
    M p a i j * u + allowance p a (j+1) ≤ allowance p a j := by
  have step : 2 * M p a 0 (j+1) ≤ M p a 0 j := by
    unfold M
    rw [← mul_div_assoc]
    apply le_trans (div_le_div_of_nonneg_right (halving hp ha hb hj) (by positivity))
    exact div_le_div_of_nonneg_left (cpos ha j).le
      (by exact_mod_cast (show 0 < p+0+j by omega))
      (by exact_mod_cast (show p+0+j ≤ p+0+(j+1) by omega))
  have H := mul_le_mul (mdecr hp ha i 0 j (Nat.zero_le _)) hw hu (mpos hp ha 0 j).le
  have hs : (0:ℝ) < scale := by exact_mod_cast spos
  unfold allowance
  linarith only [H,mul_le_mul_of_nonneg_right step hs.le]

theorem weights {h a : ℕ} {w : List ℕ} (ok : passes h a w = true) (i : ℕ) :
    0 < W w i ∧ W w i ≤ (scale:ℝ) := by
  obtain ⟨_,_,_,hl,b⟩ := accepted ok
  obtain ⟨hu,hw,_⟩ := b (min i (w.length-1)) (by omega)
  simpa only [W,weight, min_assoc,min_self] using And.intro hu hw

theorem pressure {h a : ℕ} {w : List ℕ} (ok : passes h a w = true) (i n : ℕ) :
    (∑ j ∈ range n, M (2*h) (a-2) i j * W w j) + 1 ≤ W w i := by
  obtain ⟨hh,ha,hb,hl,b⟩ := accepted ok
  have hp : 0 < 2*h := by omega
  have hm : 0 < a-2 := by omega
  let f := fun j => M (2*h) (a-2) i j * W w j
  have base : (∑ j ∈ range w.length, f j) +
      allowance (2*h) (a-2) w.length + 1 ≤ W w i := by
    let k := min i (w.length-1)
    obtain ⟨_,_,s,_⟩ := b k (by unfold k; omega)
    have eq : W w k = W w i := by simp only [k,W,weight,min_assoc,min_self]
    rw [eq] at s
    refine le_trans (add_le_add_right (add_le_add_right (sum_le_sum ?_) _) _) s
    intro j _
    exact mul_le_mul_of_nonneg_right (mdecr hp hm i k j (min_le_left _ _)) (weights ok j).1.le
  have bound : ∀ m, w.length ≤ m → (∑ j ∈ range m, f j) +
      allowance (2*h) (a-2) m + 1 ≤ W w i := by
    intro m hv
    induction m, hv using Nat.le_induction with
    | base => exact base
    | succ m hm' ih =>
      have t := budget hp hm (by omega) i (show 18 ≤ m by omega)
        (weights ok m).1.le (weights ok m).2
      rw [sum_range_succ, add_assoc (∑ j ∈ range m, f j) (f m)]
      exact le_trans (add_le_add_right (add_le_add_left t _) _) ih
  have hS : (0:ℝ) < scale := by exact_mod_cast spos
  have hs : 0 < allowance (2*h) (a-2) (max n w.length) :=
    mul_pos (mpos hp hm _ _) (by positivity)
  have t : (∑ j ∈ range n, f j) ≤ ∑ j ∈ range (max n w.length), f j :=
    sum_le_sum_of_subset_of_nonneg (range_mono (le_max_left _ _))
      (fun j _ _ => mul_nonneg (mpos hp hm _ _).le (weights ok _).1.le)
  change (∑ j ∈ range n, f j) + 1 ≤ _
  linarith only [t,hs,bound (max n w.length) (le_max_right _ _)]

#print axioms recurrence
#print axioms halving
#print axioms budget
#print axioms pressure
end
end ConeBound
