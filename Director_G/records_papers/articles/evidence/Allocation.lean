import Crossed
namespace Allocation
open Finset
open Crossed

-- Tighten the constants while keeping the same sufficient moments.
theorem pairs (p v : Fin 6 → ℝ) (u : ℝ)
    (low : 2/3 ≤ u) (vs : ∑ i, (v i)^2 = 6-u)
    (ps : ∑ i, (p i)^2 = 24+4*(∑ i, v i)) :
    ∑ i, p i < 16727/1000 := by
  have h := variance v
  have k := variance p
  rw [vs] at h
  rw [ps] at k
  norm_num at h k
  have le : ∑ i, v i ≤ 5657/1000 := by
    by_contra! g
    nlinarith
  by_contra! g
  nlinarith

theorem triples (x : Fin 16 → ℝ) (u r : ℝ)
    (low : 2/3 ≤ u) (rt : r^2 = 3) (hr : 0 ≤ r)
    (ran : ∀ i, 0 ≤ x i ∧ x i ≤ 3)
    (xs : ∑ i, (x i)^2 = 48) (spread : ∑ i, ((x i)^2-3)^2 = 32*u) :
    ∑ i, x i < 2744/100 := by
  have rr : r ≥ 1732/1000 := by
    by_contra! h
    nlinarith
  have per (i : Fin 16) : ((x i)^2-3)^2 ≤ (112/5)*((x i)^2+3-2*r*x i) := by
    obtain ⟨hn,hu⟩ := ran i
    have b : (x i+r)^2 ≤ 112/5 := by
      have : r ≤ 1733/1000 := by
        by_contra! e
        nlinarith
      nlinarith
    calc
      _ = (x i+r)^2 * (x i-r)^2 := by rw [← mul_pow,show (x i+r)*(x i-r)=(x i)^2-3 by nlinarith]
      _ ≤ (112/5)*(x i-r)^2 := mul_le_mul_of_nonneg_right b (sq_nonneg _)
      _ = _ := by nlinarith
  have h := sum_le_sum (s := univ) (fun i _ => per i)
  rw [spread,← mul_sum,sum_sub_distrib,sum_add_distrib,xs,sum_const,card_univ,
    Fintype.card_fin,nsmul_eq_mul,← mul_sum] at h
  norm_num at h
  by_contra! g
  nlinarith


def value : ℕ → ℕ
  | 0 => 0
  | 1 => 132
  | 2 => 208
  | 3 => 246
  | _ => 264

def balanced : ℕ → ℕ
  | 0 => 0
  | 1 => 24
  | 2 => 36
  | 3 => 42
  | _ => 48

theorem prices (i : ℕ) (hi : i ≤ 4) :
    value i ≤ 38*i + 132 ∧ balanced i ≤ 6*i + 24 := by
  have h : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4 := by omega
  rcases h with h | h | h | h | h <;> subst i <;> decide

theorem trits (a b c : ℕ) (ha : a ≤ 4) (hb : b ≤ 4) (hc : c ≤ 4)
    (deg : a + b + c ≤ 8) :
    value a + value b + value c ≤ 700 ∧
    balanced a + balanced b + balanced c ≤ 120 := by
  have := prices a ha
  have := prices b hb
  have := prices c hc
  omega

theorem sharp : value 3 + value 3 + value 2 = 700 ∧
    balanced 3 + balanced 3 + balanced 2 = 120 := by decide

theorem qubit (P T : ℝ) (hP : P < 16727/1000) (hT : T < 2744/100) :
    2*(16*P+3*T)/1056 < 175/264 ∧ P/24 < 16727/24000 := by
  constructor <;> linarith

theorem separation (S P B : ℝ) (u : 66508/100000 ≤ S)
    (v : 69996/100000 ≤ P) (w : 636/1000 ≤ B) :
    175/264 < S-22/10000 ∧ 16727/24000 < P-3/1000 ∧
    5/8 < B-3/1000 ∧ (300:ℝ) + 18000 ≤ 164803 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

-- A conditional Bernoulli trial. The function V is the chance that the
-- reference process reaches its count target from either successor state.
theorem dominatedStep (p q a b u v : ℝ) (p0 : 0 ≤ p) (p1 : p ≤ 1)
    (hp : p ≤ q) (a0 : a ≤ u) (b0 : b ≤ v) (inc : u ≤ v) :
    (1-p)*a+p*b ≤ (1-q)*u+q*v := by
  nlinarith [mul_nonneg (sub_nonneg.mpr p1) (sub_nonneg.mpr a0),
    mul_nonneg p0 (sub_nonneg.mpr b0),
    mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr inc)]

-- Any randomized decision at a data string has sum-of-errors contribution
-- at least that of the likelihood comparison.
theorem minimumLoss (null alt phi : ℝ) (lo : 0 ≤ phi) (hi : phi ≤ 1) :
    min null alt ≤ null*phi+alt*(1-phi) := by
  rcases le_total null alt with h | h
  · rw [min_eq_left h]
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hi)]
  · rw [min_eq_right h]
    nlinarith [mul_nonneg (sub_nonneg.mpr h) lo]

-- Binary histories are represented most recent first. Histories of zero
-- probability can be assigned any continuation obeying the same bounds.
noncomputable section
abbrev Law := List Bool → ℝ
def valid (p : Law) := ∀ h, 0 ≤ p h ∧ p h ≤ 1
def tail (p : Law) (k : ℕ) : ℕ → List Bool → ℕ → ℝ
  | 0, _, m => if k ≤ m then 1 else 0
  | n+1, h, m => (1-p h)*tail p k n (false::h) m + p h*tail p k n (true::h) (m+1)

def iid (q : ℝ) (k : ℕ) : ℕ → ℕ → ℝ
  | 0, m => if k ≤ m then 1 else 0
  | n+1, m => (1-q)*iid q k n m + q*iid q k n (m+1)

theorem iidInc (q : ℝ) (lo : 0 ≤ q) (hi : q ≤ 1) (k n m : ℕ) :
    iid q k n m ≤ iid q k n (m+1) := by
  induction n generalizing m with
  | zero =>
    simp only [iid]
    split <;> split <;> norm_num
    omega
  | succ n ih =>
    rw [iid,iid]
    exact add_le_add (mul_le_mul_of_nonneg_left (ih m) (sub_nonneg.mpr hi))
      (mul_le_mul_of_nonneg_left (ih (m+1)) lo)

theorem tailUpper (p : Law) (ok : valid p) (q : ℝ) (lo : 0 ≤ q) (hi : q ≤ 1)
    (bound : ∀ h, p h ≤ q) (k n : ℕ) (h : List Bool) (m : ℕ) :
    tail p k n h m ≤ iid q k n m := by
  induction n generalizing h m with
  | zero => simp [tail,iid]
  | succ n ih =>
    rw [tail,iid]
    exact dominatedStep _ _ _ _ _ _ (ok h).1 (ok h).2 (bound h)
      (ih _ m) (ih _ (m+1)) (iidInc q lo hi k n m)

theorem tailLower (p : Law) (ok : valid p) (q : ℝ) (lo : 0 ≤ q) (hi : q ≤ 1)
    (bound : ∀ h, q ≤ p h) (k n : ℕ) (h : List Bool) (m : ℕ) :
    iid q k n m ≤ tail p k n h m := by
  induction n generalizing h m with
  | zero => simp [tail,iid]
  | succ n ih =>
    rw [tail,iid]
    have a := iidInc q lo hi k n m
    apply le_trans (b := (1-p h)*iid q k n m + p h*iid q k n (m+1))
    · exact dominatedStep _ _ _ _ _ _ lo hi (bound h) le_rfl le_rfl a
    · exact add_le_add (mul_le_mul_of_nonneg_left (ih _ m) (sub_nonneg.mpr (ok h).2))
        (mul_le_mul_of_nonneg_left (ih _ (m+1)) (ok h).1)
end
#print axioms iidInc
#print axioms tailUpper
#print axioms tailLower
#print axioms pairs
#print axioms triples
#print axioms trits
#print axioms sharp
#print axioms qubit
#print axioms separation
#print axioms dominatedStep
#print axioms minimumLoss
end Allocation
