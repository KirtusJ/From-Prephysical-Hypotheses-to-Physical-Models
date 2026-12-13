import Mathlib

/- Minimum information among all feasible signal tables, conditional on
   explicit row and column certificates. Logs are natural. See Choice.md. -/
namespace LateChoice
open Real
noncomputable section
abbrev I := Fin 3
abbrev Mat := I → I → ℝ

def col (x : I → ℝ) (m : ℝ) := ∑ i, x i * log (x i / m)

/-- The supporting inequality includes zero entries of the competitor. -/
theorem cell (x m y n : ℝ) (hx : 0 < x) (hm : 0 < m) (hy : 0 ≤ y)
    (hn : 0 ≤ n) (hs : 0 < y → 0 < n) :
    y*log (x/m) + y - n/m*x ≤ y*log (y/n) := by
  rcases hy.eq_or_lt with e|h
  · subst y
    simp only [zero_mul, zero_add, sub_nonpos]
    exact mul_nonneg (div_nonneg hn hm.le) hx.le
  · have p := hs h
    have l := Real.log_le_sub_one_of_pos (show 0 < (x/m)/(y/n) by positivity)
    rw [Real.log_div (by positivity) (by positivity)] at l
    have z := mul_le_mul_of_nonneg_left l h.le
    rw [mul_sub y ((x/m)/(y/n)) 1, show y*((x/m)/(y/n)) = n/m*x by field_simp; ring] at z
    linarith

theorem column (x y : I → ℝ) (m n : ℝ)
    (hx : ∀ i, 0 < x i) (hy : ∀ i, 0 ≤ y i)
    (hm : ∑ i, x i = 3*m) (hn : ∑ i, y i = 3*n) :
    ∑ i, (y i-x i)*log (x i/m) ≤ col y n - col x m := by
  have mp : 0 < m := by
    rw [Fin.sum_univ_three] at hm
    linarith [hx 0,hx 1,hx 2]
  have np : 0 ≤ n := by linarith [Finset.sum_nonneg (s := Finset.univ) (fun i _ => hy i)]
  have h : ∑ i, (y i*log (x i/m) + y i - n/m*x i) ≤ col y n := by
    apply Finset.sum_le_sum
    intro i hi
    apply cell _ _ _ _ (hx i) mp (hy i) np
    intro e
    have z := Finset.single_le_sum (f := y) (fun j _ => hy j) hi
    linarith
  rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, hm, hn,
      show n/m*(3*m)=3*n by field_simp; ring] at h
  simp only [sub_mul, Finset.sum_sub_distrib]
  unfold col at *
  linarith

def slope (x m v : ℝ) := log (x/m) - log ((v-x)/(v-m))

def info (X : Mat) (avg v : I → ℝ) :=
  ∑ i, (col (fun j => X j i) (avg i) +
    col (fun j => v i-X j i) (v i-avg i))

theorem both (x y : I → ℝ) (m n v : ℝ)
    (hx : ∀ i, 0 < x i ∧ x i < v) (hy : ∀ i, 0 ≤ y i ∧ y i ≤ v)
    (hm : ∑ i, x i = 3*m) (hn : ∑ i, y i = 3*n) :
    ∑ i, (y i-x i)*slope (x i) m v ≤
    (col y n + col (fun i => v-y i) (v-n)) -
    (col x m + col (fun i => v-x i) (v-m)) := by
  have a := column x y m n (fun i => (hx i).1) (fun i => (hy i).1) hm hn
  have b := column (fun i => v-x i) (fun i => v-y i) (v-m) (v-n)
    (fun i => sub_pos.mpr (hx i).2) (fun i => sub_nonneg.mpr (hy i).2)
    (by rw [Finset.sum_sub_distrib, hm]; simp; ring)
    (by rw [Finset.sum_sub_distrib, hn]; simp; ring)
  simp only [Fin.sum_univ_three, slope] at a b ⊢
  linarith

/-- A saturated diagonal, constant off-diagonal slope and a smaller
    diagonal slope give a global certificate, without assuming that the
    competitor obeys any permutation symmetry. -/
theorem minimum (X Y : Mat) (a b v k : I → ℝ)
    (hx : ∀ j i, 0 < X j i ∧ X j i < v i) (hy : ∀ j i, 0 ≤ Y j i ∧ Y j i ≤ v i)
    (ha : ∀ i, ∑ j, X j i = 3*a i) (hb : ∀ i, ∑ j, Y j i = 3*b i)
    (mass : ∀ j, ∑ i, Y j i = ∑ i, X j i)
    (cap : ∀ j, Y j j ≤ X j j)
    (diag : ∀ j, slope (X j j) (a j) (v j) ≤ k j)
    (off : ∀ j i, i ≠ j → slope (X j i) (a i) (v i) = k j) :
    info X a v ≤ info Y b v := by
  have h : (∑ i, ∑ j, (Y j i-X j i)*slope (X j i) (a i) (v i)) ≤
      info Y b v - info X a v := by
    unfold info
    rw [← Finset.sum_sub_distrib]
    exact Finset.sum_le_sum fun i _ => both (fun j => X j i) (fun j => Y j i)
      _ _ _ (fun j => hx j i) (fun j => hy j i) (ha i) (hb i)
  rw [Finset.sum_comm] at h
  apply sub_nonneg.mp
  refine le_trans (Finset.sum_nonneg ?_) h
  intro j _
  calc
    (0:ℝ) = ∑ i, (Y j i-X j i)*k j := by
      rw [← Finset.sum_mul, Finset.sum_sub_distrib, mass, sub_self, zero_mul]
    _ ≤ _ := by
      apply Finset.sum_le_sum
      intro i _
      by_cases e : i = j
      · subst i
        exact mul_le_mul_of_nonpos_left (diag j) (sub_nonpos.mpr (cap j))
      · rw [off j i e]

theorem floor_bound (p δ α : ℝ) (cap avg : I → ℝ)
    (hp : 0 < p) (hs : ∑ i, avg i = p) (hc : ∑ i, cap i = p-δ)
    (h : ∀ i, (1-α)*avg i ≤ cap i) : δ/p ≤ α := by
  have a := Finset.sum_le_sum (s := Finset.univ) (fun i _ => h i)
  rw [← Finset.mul_sum, hs, hc] at a
  rw [div_le_iff₀ hp]
  linarith

theorem complementary (p δ v u z a : ℝ) (hp : 0 < p) (hd : 0 ≤ δ)
    (hv : p ≤ v) (hz : z ≤ u+δ) (hu : (1-δ/p)*a = u) :
    (1-δ/p)*(v-a) ≤ v-z := by
  have e := mul_le_mul_of_nonneg_left hv (div_nonneg hd hp.le)
  rw [div_mul_cancel₀ _ hp.ne'] at e
  linarith

/-- Decompose the conditional setting distribution into a nominal draw
    and a residual draw, both normalized. -/
theorem refresh (r q : I → ℝ) (α : ℝ) (h : 0 < α)
    (hr : ∑ i, r i = 1) (hq : ∑ i, q i = 1)
    (hf : ∀ i, (1-α)*r i ≤ q i) :
    ∃ v : I → ℝ, (∀ i, 0 ≤ v i) ∧ ∑ i, v i = 1 ∧
    ∀ i, q i = (1-α)*r i + α*v i := by
  refine ⟨fun i => (q i-(1-α)*r i)/α,
    fun i => div_nonneg (sub_nonneg.mpr (hf i)) h.le, ?_, ?_⟩
  · rw [← Finset.sum_div, Finset.sum_sub_distrib, ← Finset.mul_sum, hr, hq]
    field_simp
  · intro i
    rw [mul_div_cancel₀ _ h.ne']
    ring

/-- Conditional on each full pre-choice history and hidden strategy, the
    early label need not be independent of that strategy. -/
theorem late_null (r q : I → ℝ) (α : ℝ) (hr : ∀ i, 0 < r i) (hq : ∀ i, 0 ≤ q i)
    (hf : ∀ i, (1-α)*r i ≤ q i)
    (w : I) (d : Bool) (b : I → Bool) :
    (1-α)*(if d then (1:ℝ) else 0) ≤
      ∑ j, q j/r j * ((if j = w ∧ b j = false then (1:ℝ) else 0) +
        (if d = true ∧ b j = true then 1 else 0)) := by
  let f (j : I) : ℝ := q j/r j * ((if j = w ∧ b j = false then 1 else 0) +
    (if d = true ∧ b j = true then 1 else 0))
  have a : ∀ j ∈ Finset.univ, 0 ≤ f j := by
    intro j _
    apply mul_nonneg (div_nonneg (hq j) (hr j).le)
    split_ifs <;> norm_num
  refine le_trans ?_ (Finset.single_le_sum a (Finset.mem_univ w))
  have p := a w (Finset.mem_univ w)
  have l := (le_div_iff₀ (hr w)).mpr (hf w)
  cases d
  · simpa using p
  · cases e : b w <;> simpa [f,e] using l

/-- For a fixed hidden label w the upward bias on the target click
    is bounded by the failure probability f on a trusted audit.
    z bounds the cross term by Cauchy--Schwarz. -/
theorem audit (q f z : ℝ) (hz : z^2 ≤ 2*q*(1-q))
    (hf : 1+q-2*z ≤ 3*f) :
    65*(1-3*q) ≤ 2+4158*f := by
  have a : 2*z ≤ 21/22*(1-q) + 44/21*q := by
    by_contra! e
    have p : 0 ≤ 21/22*(1-q) + 44/21*q := by nlinarith [sq_nonneg z]
    nlinarith [sq_nonneg (21/22*(1-q)-44/21*q), mul_self_lt_mul_self p e]
  linarith

theorem audit_payoff (q f v : ℝ) (d : Bool)
    (c : 65*(1-3*q) ≤ 2+4158*f)
    (hit : (if d then q else 0) ≤ v) :
    63*(if d then (1:ℝ) else 0)-195*v ≤ 4158*(if d then f else 0) := by
  cases d <;> simp at * <;> linarith

/-- Supporting plane for the joint click and failed-selector probability.
    x is the square root of the candidate triple, y the competitor. -/
theorem plane (a b c u v w : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    (u+v+w)^2 ≤ (a+b+c)*(u^2/a + v^2/b + w^2/c) := by
  have g : ∀ x y m n : ℝ, 0 < m → 0 < n → 2*x*y ≤ m*(y^2/n)+n*(x^2/m) := by
    intro x y m n hm hn
    apply le_of_mul_le_mul_left _ (mul_pos hm hn)
    rw [show m*n*(m*(y^2/n)+n*(x^2/m)) = m^2*y^2+n^2*x^2 by field_simp; ring]
    nlinarith [sq_nonneg (m*y-n*x)]
  linarith [g u v a b ha hb, g v w b c hb hc, g w u c a hc ha,
    show a*(u^2/a)=u^2 by field_simp, show b*(v^2/b)=v^2 by field_simp,
    show c*(w^2/c)=w^2 by field_simp]

/-- Weighted selector inequality on the three outcome norms. -/
theorem weighted (a b c u v w : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (h : 1/a + 1/b + 1/c ≤ 3) :
    (u+v+w)^2 ≤ 3*(a*u^2+b*v^2+c*w^2) := by
  have H := plane (1/a) (1/b) (1/c) u v w (by positivity) (by positivity) (by positivity)
  simp only [div_div_eq_mul_div, div_one] at H
  rw [mul_comm a, mul_comm b, mul_comm c]
  exact H.trans (mul_le_mul_of_nonneg_right h (by positivity))

/-- Coefficients scaled by 10^9. The two outer labels are symmetric. -/
theorem recorded (u v w f : ℝ) (hf : (u^2+v^2+w^2) - (u+v+w)^2/3 ≤ f) :
    12801480*(u^2+w^2)+21144440*v^2 - 1000000000*f ≤ 48607930*u^2 ∧
    12801480*(u^2+w^2)+21144440*v^2 - 1000000000*f ≤ 47769938*v^2 ∧
    12801480*(u^2+w^2)+21144440*v^2 - 1000000000*f ≤ 48607930*w^2 := by
  refine ⟨?_, ?_, ?_⟩
  · linarith only [hf, weighted (1035806450/1000000000) (978855560/1000000000)
      (987198520/1000000000) u v w (by norm_num) (by norm_num) (by norm_num) (by norm_num)]
  · linarith only [hf, weighted (987198520/1000000000) (1026625498/1000000000)
      (987198520/1000000000) u v w (by norm_num) (by norm_num) (by norm_num) (by norm_num)]
  · linarith only [hf, weighted (987198520/1000000000) (978855560/1000000000)
      (1035806450/1000000000) u v w (by norm_num) (by norm_num) (by norm_num) (by norm_num)]

theorem row_optimal (X Y G : Mat) (k : I → ℝ)
    (mass : ∀ j, ∑ i, Y j i = ∑ i, X j i)
    (cap : ∀ j, Y j j ≤ X j j) (diag : ∀ j, G j j ≤ k j)
    (off : ∀ j i, i ≠ j → G j i = k j) :
    0 ≤ ∑ j, ∑ i, (Y j i-X j i)*G j i := by
  apply Finset.sum_nonneg
  intro j _
  calc
    (0:ℝ) = ∑ i, (Y j i-X j i)*k j := by
      rw [← Finset.sum_mul, Finset.sum_sub_distrib, mass, sub_self, zero_mul]
    _ ≤ _ := by
      apply Finset.sum_le_sum
      intro i _
      by_cases e : i = j
      · subst i
        exact mul_le_mul_of_nonpos_left (diag j) (sub_nonpos.mpr (cap j))
      · rw [off j i e]

end
#print axioms weighted
#print axioms recorded
#print axioms audit
#print axioms audit_payoff
#print axioms plane
#print axioms row_optimal
#print axioms cell
#print axioms column
#print axioms both
#print axioms minimum
#print axioms floor_bound
#print axioms complementary
#print axioms refresh
#print axioms late_null
end LateChoice
