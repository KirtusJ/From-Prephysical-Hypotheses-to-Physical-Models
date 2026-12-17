import Mathlib.Analysis.Analytic.Uniqueness
import Mathlib.Analysis.Analytic.Constructions
import Mathlib.Analysis.SpecialFunctions.Complex.Analytic
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Series
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.Analytic.OfScalars
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

open Filter Set
open scoped Topology
namespace SpectrumRecovery

/- A real analytic version of the branch separation argument.
   Clearing the denominators leaves products of distinct square roots.
   The coefficient functions are required to be real analytic on ℝ. -/

theorem shifted_sqrt {x a : ℝ} (h : 0 < x + a) :
    AnalyticAt ℝ (fun y : ℝ => Real.sqrt (y + a)) x := by
  have idp : AnalyticAt ℝ (fun y : ℝ => y + a) x :=
    analyticAt_id.add analyticAt_const
  have aux : AnalyticAt ℝ (fun y : ℝ => Real.exp (Real.log (y + a) * (1 / 2))) x :=
    ((idp.log h).mul analyticAt_const).rexp'
  apply aux.congr
  filter_upwards [lt_mem_nhds (show -a < x by linarith)] with t ht
  change -a < t at ht
  simp only [Real.sqrt_eq_rpow, Real.rpow_def_of_pos (show 0 < t + a by linarith)]

noncomputable def bundle (w : Finset ℝ) (g : Finset ℝ → ℝ → ℝ) (x : ℝ) :=
  ∑ p ∈ w.powerset, g p x * ∏ t ∈ p, Real.sqrt (x+t)

theorem bundle_analytic (w : Finset ℝ) (g : Finset ℝ → ℝ → ℝ)
    (hg : ∀ p, AnalyticOnNhd ℝ (g p) univ)
    {b : ℝ} (hb : ∀ t ∈ w, b ≤ t) :
    AnalyticOnNhd ℝ (bundle w g) (Ioi (-b)) := by
  intro x hx
  change -b < x at hx
  apply Finset.analyticAt_sum (f := fun p x => g p x * ∏ t ∈ p, Real.sqrt (x+t))
  intro p hp
  apply (hg p x (mem_univ _)).mul
  apply Finset.analyticAt_prod (f := fun t x => Real.sqrt (x+t))
  intro t ht
  exact shifted_sqrt (by linarith [hb t ((Finset.mem_powerset.mp hp) ht)])

theorem bundle_insert (w : Finset ℝ) (g : Finset ℝ → ℝ → ℝ)
    {a : ℝ} (ha : a ∉ w) (x : ℝ) :
    bundle (insert a w) g x =
      bundle w g x + Real.sqrt (x+a) * bundle w (fun p => g (insert a p)) x := by
  unfold bundle
  rw [Finset.sum_powerset_insert ha, Finset.mul_sum]
  congr 1
  apply Finset.sum_congr rfl
  intro p hp
  have hn : a ∉ p := fun hh => ha ((Finset.mem_powerset.mp hp) hh)
  rw [Finset.prod_insert hn]
  ring

theorem continue_zero {f : ℝ → ℝ} {b z : ℝ}
    (hf : AnalyticOnNhd ℝ f (Ioi (-b))) (hz : -b < z)
    (he : ∀ᶠ x in 𝓝 z, f x = 0) : ∀ x > -b, f x = 0 := by
  have h := hf.eqOn_of_preconnected_of_eventuallyEq
    (g := fun _ => 0) analyticOnNhd_const isPreconnected_Ioi
    (show z ∈ Ioi (-b) from hz) he
  exact fun _ hx => h hx

theorem separate_min {f g : ℝ → ℝ} {a b z : ℝ}
    (hb : a < b) (hz : -a < z)
    (hf : AnalyticOnNhd ℝ f (Ioi (-b))) (hg : AnalyticOnNhd ℝ g (Ioi (-b)))
    (he : ∀ᶠ x in 𝓝 z, f x + Real.sqrt (x+a) * g x = 0) :
    (∀ᶠ x in 𝓝 z, f x = 0) ∧ ∀ᶠ x in 𝓝 z, g x = 0 := by
  have sq : ∀ x > -b, f x ^ 2 - (x+a) * (g x) ^ 2 = 0 := by
    apply continue_zero (z := z) _ (by linarith)
    · filter_upwards [he, lt_mem_nhds hz] with x e h
      change -a < x at h
      rw [show f x = -(Real.sqrt (x+a) * g x) by linarith,
          neg_sq, mul_pow, Real.sq_sqrt (by linarith)]
      exact sub_self _
    · intro x hx
      exact ((hf x hx).pow 2).sub
        ((analyticAt_id.add analyticAt_const).mul ((hg x hx).pow 2))
  obtain ⟨r, hr, hr'⟩ := exists_between (show -b < -a by linarith)
  have both : ∀ᶠ x in 𝓝 r, f x = 0 ∧ g x = 0 := by
    filter_upwards [Ioo_mem_nhds hr hr'] with x hx
    have eq := sq x hx.1
    have ng : x + a < 0 := by linarith [hx.2]
    have hgn : g x = 0 := by
      by_contra h
      have bad := mul_neg_of_neg_of_pos ng (sq_pos_of_ne_zero h)
      nlinarith [sq_nonneg (f x)]
    rw [hgn] at eq
    exact ⟨by nlinarith, hgn⟩
  have ht : ∀ᶠ x in 𝓝 z, -b < x := lt_mem_nhds (show -b < z by linarith)
  exact ⟨ht.mono (fun x hx => continue_zero hf hr (both.mono (fun _ h => h.1)) x hx),
         ht.mono (fun x hx => continue_zero hg hr (both.mono (fun _ h => h.2)) x hx)⟩

/-- Distinct radical monomials are independent over everywhere real analytic
    coefficients. No assumption about the non-real poles of any response. -/
theorem radical_independence (w : Finset ℝ) {z : ℝ}
    (hz : ∀ a ∈ w, -a < z) (g : Finset ℝ → ℝ → ℝ)
    (hg : ∀ p, AnalyticOnNhd ℝ (g p) univ)
    (he : ∀ᶠ x in 𝓝 z, bundle w g x = 0) :
    ∀ p ⊆ w, ∀ x, g p x = 0 := by
  induction w using Finset.induction_on_min generalizing g with
  | h0 =>
    intro p hp x
    have p0 : p = ∅ := Finset.subset_empty.mp hp
    subst p
    have h : g ∅ = (fun _ => 0) := by
      apply (hg ∅).eq_of_eventuallyEq analyticOnNhd_const (z₀ := z)
      filter_upwards [he] with t ht
      simpa [bundle] using ht
    exact congrFun h x
  | step a w hmin ih =>
    have ha : a ∉ w := fun h => lt_irrefl _ (hmin a h)
    obtain ⟨b, ab, bw⟩ : ∃ b, a < b ∧ ∀ t ∈ w, b ≤ t := by
      by_cases hw : w.Nonempty
      · exact ⟨w.min' hw, hmin _ (w.min'_mem hw), fun t ht => w.min'_le t ht⟩
      · exact ⟨a + 1, by linarith, fun t ht => (hw ⟨t, ht⟩).elim⟩
    have he' : ∀ᶠ x in 𝓝 z, bundle w g x + Real.sqrt (x+a) *
        bundle w (fun p => g (insert a p)) x = 0 := by
      filter_upwards [he] with t ht
      rwa [bundle_insert w g ha] at ht
    have sep := separate_min ab (hz a (Finset.mem_insert_self _ _))
      (bundle_analytic w g hg bw)
      (bundle_analytic w (fun p => g (insert a p)) (fun _ => hg _) bw) he'
    have hw : ∀ i ∈ w, -i < z := fun i hi => hz i (Finset.mem_insert_of_mem hi)
    intro p hp
    by_cases hpa : a ∈ p
    · have hsub : p.erase a ⊆ w := by
        intro t ht
        exact (Finset.mem_insert.mp (hp (Finset.mem_of_mem_erase ht))).resolve_left
          (Finset.ne_of_mem_erase ht)
      simpa only [Finset.insert_erase hpa] using
        ih hw (fun t => g (insert a t)) (fun _ => hg _) sep.2 (p.erase a) hsub
    · exact ih hw g hg sep.1 p (fun t ht =>
        (Finset.mem_insert.mp (hp ht)).resolve_left (by rintro rfl; exact hpa ht))

open FormalMultilinearSeries
open scoped NNReal ENNReal

noncomputable def coeff (j n : ℕ) : ℝ :=
  ((Nat.factorial (2*n+j) : ℕ) : ℝ)⁻¹

noncomputable def part (j : ℕ) : ℝ → ℝ :=
  ofScalarsSum (coeff j)

theorem part_analytic (j : ℕ) : AnalyticOnNhd ℝ (part j) univ := by
  let p := ofScalars ℝ (coeff j)
  have big : p.radius = ⊤ := by
    apply ENNReal.eq_top_of_forall_nnreal_le
    intro r
    refine p.le_radius_of_bound (Real.exp r) (fun n => ?_)
    dsimp only [p]
    rw [ofScalars_norm, Real.norm_eq_abs, coeff, abs_of_pos (by positivity),
        ← div_eq_inv_mul]
    refine le_trans ?_ (Real.pow_div_factorial_le_exp r r.2 n)
    apply div_le_div_of_nonneg_left (by positivity) (by positivity)
    exact_mod_cast Nat.factorial_le (show n ≤ 2*n+j by omega)
  intro x _
  have pos : 0 < p.radius := big.symm ▸ ENNReal.zero_lt_top
  refine (p.hasFPowerSeriesOnBall pos).analyticAt_of_mem ?_
  rw [EMetric.mem_ball, big]
  exact edist_lt_top _ _

theorem part_cosh (x : ℝ) : part 0 (x^2) = Real.cosh x := by
  rw [part, ofScalars_sum_eq, Real.cosh_eq_tsum]
  apply tsum_congr
  intro n
  simp only [coeff, add_zero, smul_eq_mul, pow_mul, div_eq_inv_mul]

theorem part_sinh (x : ℝ) : x * part 1 (x^2) = Real.sinh x := by
  rw [part, ofScalars_sum_eq, Real.sinh_eq_tsum, ← tsum_mul_left]
  apply tsum_congr
  intro n
  simp only [coeff, smul_eq_mul, pow_add, pow_mul, div_eq_inv_mul]
  ring

noncomputable def evenC (k a x : ℝ) := part 0 (k^2 * (x+a))
noncomputable def oddH (k a x : ℝ) := k * part 1 (k^2 * (x+a))
noncomputable def den (k a x : ℝ) := (x+a) * oddH k a x ^ 2

theorem evenC_analytic (k a : ℝ) : AnalyticOnNhd ℝ (evenC k a) univ :=
  fun x _ => (part_analytic 0 (k^2*(x+a)) (mem_univ _)).comp
    (f := fun y : ℝ => k^2 * (y+a)) (analyticAt_const.mul (analyticAt_id.add analyticAt_const))

theorem oddH_analytic (k a : ℝ) : AnalyticOnNhd ℝ (oddH k a) univ := by
  intro x _
  have h := (part_analytic 1 (k^2*(x+a)) (mem_univ _)).comp
    (f := fun y : ℝ => k^2 * (y+a)) (analyticAt_const.mul (analyticAt_id.add analyticAt_const))
  exact (analyticAt_const (v := k)).mul h

theorem den_analytic (k a : ℝ) : AnalyticOnNhd ℝ (den k a) univ := by
  intro x hx
  exact (analyticAt_id.add (analyticAt_const (v := a))).mul ((oddH_analytic k a x hx).pow 2)

theorem evenC_eq (k : ℝ) {x a : ℝ} (h : 0 ≤ x+a) :
    evenC k a x = Real.cosh (k * Real.sqrt (x+a)) := by
  rw [evenC, ← part_cosh, mul_pow, Real.sq_sqrt h]

theorem oddH_eq (k : ℝ) {x a : ℝ} (h : 0 ≤ x+a) :
    Real.sqrt (x+a) * oddH k a x = Real.sinh (k * Real.sqrt (x+a)) := by
  rw [oddH, ← part_sinh, mul_pow, Real.sq_sqrt h]
  ring

theorem den_eq (k : ℝ) {x a : ℝ} (h : 0 ≤ x+a) :
    den k a x = Real.sinh (k * Real.sqrt (x+a)) ^ 2 := by
  rw [den, ← oddH_eq k h, mul_pow, Real.sq_sqrt h]

theorem den_pos {k x a : ℝ} (hk : 0 < k) (h : 0 < x+a) :
    0 < den k a x := by
  rw [den_eq k h.le]
  exact pow_pos (Real.sinh_pos_iff.mpr (mul_pos hk (Real.sqrt_pos.mpr h))) _

theorem oddH_pos {k x a : ℝ} (hk : 0 < k) (h : 0 < x+a) :
    0 < oddH k a x := by
  apply pos_of_mul_pos_right _ (Real.sqrt_nonneg (x+a))
  rw [oddH_eq k h.le]
  exact Real.sinh_pos_iff.mpr (mul_pos hk (Real.sqrt_pos.mpr h))

noncomputable def polynomial (k : ℝ) (w : Finset ℝ) (r : ℝ → ℝ) (c x : ℝ) :=
  c * ∏ a ∈ w, den k a x + ∑ a ∈ w, r a * ∏ b ∈ w.erase a, den k b x

noncomputable def diagonal (k : ℝ) (w : Finset ℝ) (r : ℝ → ℝ) (c x : ℝ) :=
  c + ∑ a ∈ w, r a / den k a x

theorem polynomial_analytic (k : ℝ) (w : Finset ℝ) (r : ℝ → ℝ) (c : ℝ) :
    AnalyticOnNhd ℝ (polynomial k w r c) univ := by
  intro x hx
  have prodA (v : Finset ℝ) : AnalyticAt ℝ (fun t => ∏ a ∈ v, den k a t) x :=
    Finset.analyticAt_prod (f := fun a t => den k a t) v (fun a _ => den_analytic k a x hx)
  apply (analyticAt_const.mul (prodA w)).add
  apply Finset.analyticAt_sum (f := fun a t => r a * ∏ b ∈ w.erase a, den k b t)
  exact fun a _ => analyticAt_const.mul (prodA _)

theorem clear_diagonal {k x : ℝ} (hk : 0 < k) (w : Finset ℝ) (r : ℝ → ℝ) (c : ℝ)
    (h : ∀ a ∈ w, 0 < x+a) :
    diagonal k w r c x * ∏ a ∈ w, den k a x = polynomial k w r c x := by
  unfold diagonal polynomial
  rw [add_mul, Finset.sum_mul]
  congr 1
  apply Finset.sum_congr rfl
  intro a ha
  have ne := (den_pos hk (h a ha)).ne'
  rw [← Finset.mul_prod_erase _ _ ha, ← mul_assoc, div_mul_cancel₀ _ ne]

theorem diagonal_independence {k z : ℝ} (hk : 0 < k) (w : Finset ℝ)
    (hw : ∀ a ∈ w, 0 < a) (hz : 0 < z) (r : ℝ → ℝ) (c : ℝ)
    (he : ∀ᶠ x in 𝓝 z, diagonal k w r c x = 0) :
    c = 0 ∧ ∀ a ∈ w, r a = 0 := by
  induction w using Finset.induction_on_min with
  | h0 =>
    have h := he.self_of_nhds
    simpa [diagonal] using h
  | step a w hmin ih =>
    have ha : a ∉ w := fun h => lt_irrefl _ (hmin a h)
    have hp : polynomial k (insert a w) r c = fun _ => 0 := by
      apply (polynomial_analytic k (insert a w) r c).eq_of_eventuallyEq
        analyticOnNhd_const (z₀ := z)
      filter_upwards [he, lt_mem_nhds hz] with t ht ht0
      rw [← clear_diagonal hk _ _ _ (fun b hb => add_pos ht0 (hw b hb)), ht, zero_mul]
    have h0 := congrFun hp (-a)
    have zero : den k a (-a) = 0 := by simp [den]
    have gaps : 0 < ∏ b ∈ w, den k b (-a) :=
      Finset.prod_pos fun b hb => den_pos hk (by linarith [hmin b hb])
    have other : (∑ b ∈ w, r b * ∏ t ∈ (insert a w).erase b, den k t (-a)) = 0 := by
      apply Finset.sum_eq_zero
      intro b hb
      rw [Finset.prod_eq_zero (Finset.mem_erase.mpr ⟨(hmin b hb).ne,
        Finset.mem_insert_self _ _⟩) zero, mul_zero]
    have h1 : r a = 0 := by
      rw [polynomial, Finset.prod_insert ha, zero, Finset.sum_insert ha,
        Finset.erase_insert ha, other, add_zero, zero_mul, mul_zero, zero_add] at h0
      exact (mul_eq_zero.mp h0).resolve_right gaps.ne'
    have small := ih (fun b hb => hw b (Finset.mem_insert_of_mem hb)) (by
      filter_upwards [he] with t ht
      simpa only [diagonal, Finset.sum_insert ha, h1, zero_div, zero_add] using ht)
    refine ⟨small.1, fun b hb => ?_⟩
    rcases Finset.mem_insert.mp hb with rfl | hb
    · exact h1
    · exact small.2 b hb

/- A nonempty set p labels a product of radicals. For the physical kernel
   p is a pair of distinct endpoints. A and B count its two orientations.
   Zero multiplicities allow subsets which are not pairs. -/

noncomputable def evenProd (k : ℝ) (p : Finset ℝ) (x : ℝ) :=
  ∏ a ∈ p, evenC k a x

noncomputable def oddProd (k : ℝ) (p : Finset ℝ) (x : ℝ) :=
  ∏ a ∈ p, Real.sinh (k * Real.sqrt (x+a))

noncomputable def shape (k : ℝ) (p : Finset ℝ) (A B c d x : ℝ) :=
  A * (c - evenProd k p x) + B * (d - evenProd k p x)

theorem evenProd_mono {k : ℝ} (hk : 0 < k) (p : Finset ℝ)
    (hn : p.Nonempty) (hp : ∀ a ∈ p, 0 < a) :
    evenProd k p 1 < evenProd k p 2 := by
  have hlt (a : ℝ) (ha : a ∈ p) : evenC k a 1 < evenC k a 2 := by
    have h := hp _ ha
    rw [evenC_eq k (by positivity), evenC_eq k (by positivity)]
    apply Real.cosh_strictMonoOn (mem_Ici.mpr (by positivity)) (mem_Ici.mpr (by positivity))
    exact mul_lt_mul_of_pos_left (Real.sqrt_lt_sqrt (by positivity) (by linarith)) hk
  obtain ⟨a, ha⟩ := hn
  apply Finset.prod_lt_prod _ (fun _ hb => (hlt _ hb).le) ⟨a, ha, hlt a ha⟩
  intro b hb
  rw [evenC_eq k (by linarith [hp _ hb])]
  exact Real.cosh_pos _

theorem shape_independence {k : ℝ} (hk : 0 < k) (p : Finset ℝ)
    (hn : p.Nonempty) (hp : ∀ a ∈ p, 0 < a) {A B c d : ℝ} (hcd : c ≠ d)
    (he : ∀ x > 0, shape k p A B c d x = 0) : A = 0 ∧ B = 0 := by
  have f := he 1 (by norm_num)
  have g := he 2 (by norm_num)
  simp only [shape] at f g
  have h : (A+B) * (evenProd k p 2 - evenProd k p 1) = 0 := by
    linear_combination f - g
  have h₁ := (mul_eq_zero.mp h).resolve_right (sub_pos.mpr (evenProd_mono hk p hn hp)).ne'
  have h₂ : A * (c-d) = 0 := by
    linear_combination f - (d - evenProd k p 1)*h₁
  have a := (mul_eq_zero.mp h₂).resolve_right (sub_ne_zero.mpr hcd)
  exact ⟨a, by linarith⟩

noncomputable def envelope (k : ℝ) (w p : Finset ℝ) (A B c d x : ℝ) :=
  shape k p A B c d x * (∏ t ∈ p, oddH k t x) * ∏ t ∈ w \ p, den k t x

theorem envelope_analytic (k : ℝ) (w p : Finset ℝ) (A B c d : ℝ) :
    AnalyticOnNhd ℝ (envelope k w p A B c d) univ := by
  intro x hx
  have e : AnalyticAt ℝ (evenProd k p) x :=
    Finset.analyticAt_prod (f := fun a t => evenC k a t) p (fun a _ => evenC_analytic k a x hx)
  have s : AnalyticAt ℝ (shape k p A B c d) x :=
    (analyticAt_const.mul (analyticAt_const.sub e)).add
    (analyticAt_const.mul (analyticAt_const.sub e))
  have o := Finset.analyticAt_prod (f := fun a t => oddH k a t) (c := x) p
    (fun a _ => oddH_analytic k a x hx)
  exact (s.mul o).mul (Finset.analyticAt_prod (f := fun a t => den k a t)
    (w \ p) (fun a _ => den_analytic k a x hx))

theorem clear_edge {k x : ℝ} (hk : 0 < k) (w p : Finset ℝ) (hp : p ⊆ w)
    (A B c d : ℝ) (h : ∀ a ∈ w, 0 < x+a) :
    shape k p A B c d x / oddProd k p x * ∏ a ∈ w, den k a x =
      envelope k w p A B c d x * ∏ a ∈ p, Real.sqrt (x+a) := by
  have hpos : 0 < oddProd k p x := Finset.prod_pos fun a ha =>
    Real.sinh_pos_iff.mpr (mul_pos hk (Real.sqrt_pos.mpr (h a (hp ha))))
  have dq : (∏ a ∈ p, den k a x) = (oddProd k p x)^2 := by
    unfold oddProd
    rw [← Finset.prod_pow]
    exact Finset.prod_congr rfl fun a ha => den_eq k (h _ (hp ha)).le
  have sq : (∏ a ∈ p, Real.sqrt (x+a)) * (∏ a ∈ p, oddH k a x) = oddProd k p x := by
    rw [← Finset.prod_mul_distrib]
    exact Finset.prod_congr rfl fun a ha => oddH_eq k (h _ (hp ha)).le
  rw [← Finset.prod_sdiff (f := fun a => den k a x) hp, dq, envelope]
  generalize shape k p A B c d x = t
  calc
    _ = t * (∏ a ∈ w \ p, den k a x) * oddProd k p x := by
      field_simp
      ring
    _ = _ := by rw [← sq]; ring

/- The signed difference, twice the response. Put all constant
   contributions into b, all repeated endpoints into r. -/
noncomputable def response (k : ℝ) (w : Finset ℝ) (r : ℝ → ℝ) (b : ℝ)
    (A B c d : Finset ℝ → ℝ) (x : ℝ) :=
  ∑ p ∈ w.powerset, if p = ∅ then diagonal k w r b x
    else shape k p (A p) (B p) (c p) (d p) x / oddProd k p x

theorem response_independence {k z : ℝ} (hk : 0 < k) (hz : 0 < z)
    (w : Finset ℝ) (hw : ∀ a ∈ w, 0 < a) (r : ℝ → ℝ) (b : ℝ)
    (A B c d : Finset ℝ → ℝ)
    (hcd : ∀ p ⊆ w, p.Nonempty → c p ≠ d p)
    (he : ∀ᶠ x in 𝓝 z, response k w r b A B c d x = 0) :
    (b = 0 ∧ ∀ a ∈ w, r a = 0) ∧
    ∀ p ⊆ w, p.Nonempty → A p = 0 ∧ B p = 0 := by
  let g := fun p : Finset ℝ =>
    if p = ∅ then polynomial k w r b
    else envelope k w p (A p) (B p) (c p) (d p)
  have hg : ∀ p, AnalyticOnNhd ℝ (g p) univ := by
    intro p
    dsimp only [g]
    split
    · exact polynomial_analytic _ _ _ _
    · exact envelope_analytic _ _ _ _ _ _ _
  have hzero : ∀ᶠ x in 𝓝 z, bundle w g x = 0 := by
    filter_upwards [he, lt_mem_nhds hz] with x hx hx0
    have pos : ∀ a ∈ w, 0 < x+a := fun a ha => add_pos hx0 (hw a ha)
    have eq : response k w r b A B c d x * ∏ a ∈ w, den k a x = bundle w g x := by
      rw [response, bundle, Finset.sum_mul]
      apply Finset.sum_congr rfl
      intro p hp
      dsimp only [g]
      by_cases hempty : p = ∅
      · simp only [hempty, if_true, Finset.prod_empty, mul_one]
        exact clear_diagonal hk w r b pos
      · simp only [if_neg hempty]
        exact clear_edge hk w p (Finset.mem_powerset.mp hp) _ _ _ _ pos
    rw [← eq, hx, zero_mul]
  have kill := radical_independence w (z := z) (fun a ha => by linarith [hw a ha]) g hg hzero
  constructor
  · apply diagonal_independence hk w hw hz
    filter_upwards [lt_mem_nhds hz] with x hx
    have pos : ∀ a ∈ w, 0 < x+a := fun a ha => add_pos hx (hw a ha)
    have eq : polynomial k w r b x = 0 := by
      simpa [g] using kill ∅ (Finset.empty_subset w) x
    rw [← clear_diagonal hk w r b pos] at eq
    have hprod : 0 < ∏ a ∈ w, den k a x :=
      Finset.prod_pos fun a ha => den_pos hk (pos a ha)
    exact (mul_eq_zero.mp eq).resolve_right hprod.ne'
  · intro p hp hn
    apply shape_independence hk p hn (fun a ha => hw a (hp ha)) (hcd p hp hn)
    intro x hx
    have e := kill p hp x
    simp only [g, if_neg hn.ne_empty, envelope] at e
    have pos1 : 0 < ∏ a ∈ p, oddH k a x :=
      Finset.prod_pos fun a ha => oddH_pos hk (add_pos hx (hw a (hp ha)))
    have pos2 : 0 < ∏ a ∈ w \ p, den k a x :=
      Finset.prod_pos fun a ha => den_pos hk (add_pos hx (hw a (Finset.mem_sdiff.mp ha).1))
    exact (mul_eq_zero.mp ((mul_eq_zero.mp e).resolve_right pos2.ne')).resolve_right pos1.ne'

/- Write F for twice the per-spin occupation at transverse momentum squared x.
   Here c is cosh(2 k r), a and b are squared endpoint energies minus x. -/
noncomputable def transition (k a b c x : ℝ) :=
  (c - Real.cosh (k * (Real.sqrt (x+a) - Real.sqrt (x+b)))) /
    (Real.sinh (k * Real.sqrt (x+a)) * Real.sinh (k * Real.sqrt (x+b)))

theorem transition_one {k a b x : ℝ} (hk : 0 < k)
    (ha : 0 < x+a) (hb : 0 < x+b) (c : ℝ) :
    transition k a b c x = 1 +
      (c - evenC k a x * evenC k b x) /
        (Real.sinh (k * Real.sqrt (x+a)) * Real.sinh (k * Real.sqrt (x+b))) := by
  have ne : 0 < Real.sinh (k * Real.sqrt (x+a)) * Real.sinh (k * Real.sqrt (x+b)) :=
    mul_pos (Real.sinh_pos_iff.mpr (mul_pos hk (Real.sqrt_pos.mpr ha)))
      (Real.sinh_pos_iff.mpr (mul_pos hk (Real.sqrt_pos.mpr hb)))
  rw [transition, mul_sub, Real.cosh_sub, evenC_eq k ha.le, evenC_eq k hb.le]
  rw [show ∀ p q r : ℝ, p - (q-r) = p-q+r from fun p q r => by ring, add_div,
    div_self ne.ne', add_comm]

theorem transition_equal {k a x : ℝ} (ha : 0 < x+a) (c : ℝ) :
    transition k a a c x = (c-1) / den k a x := by
  simp only [transition, sub_self, mul_zero, Real.cosh_zero, den_eq k ha.le, sq]

theorem transition_pair {k a b x : ℝ} (hk : 0 < k)
    (ha : 0 < x+a) (hb : 0 < x+b) (hab : a ≠ b) (A B c d : ℝ) :
    A * transition k a b c x + B * transition k b a d x =
      (A+B) + shape k {a,b} A B c d x / oddProd k {a,b} x := by
  rw [transition_one hk ha hb, transition_one hk hb ha]
  simp only [shape, evenProd, oddProd, Finset.prod_insert (show a ∉ ({b} : Finset ℝ)
    by simpa using hab), Finset.prod_singleton]
  rw [mul_comm (evenC k b x), mul_comm (Real.sinh (k * Real.sqrt (x+b)))]
  simp only [div_eq_mul_inv]
  ring

theorem c_nontrivial {k r : ℝ} (hk : 0 < k) (hr : 0 < r) :
    1 < Real.cosh (2*k*r) := by
  have u := Real.cosh_strictMonoOn (mem_Ici.mpr le_rfl)
    (mem_Ici.mpr (show 0 ≤ 2*k*r by positivity)) (show (0:ℝ) < 2*k*r by positivity)
  simpa using u

theorem orientation {d m q : ℝ} (hd : 0 < d) :
    4*((d*m)^2 + q^2) = ((1-d)^2*m^2 + 4*q^2) + (3*d-1)/(1+d)*((1+d)^2*m^2) := by
  field_simp
  ring

theorem orientation_ne {d k a b r t : ℝ} (hd : 0 < d) (h : d < 1)
    (hk : 0 < k) (hab : a ≠ b) (hr : 0 < r) (ht : 0 < t)
    (he : 4*r^2 = a + (3*d-1)/(1+d)*b) (hf : 4*t^2 = b + (3*d-1)/(1+d)*a) :
    Real.cosh (2*k*r) ≠ Real.cosh (2*k*t) := by
  intro hc
  have i := Real.cosh_strictMonoOn.injOn
    (mem_Ici.mpr (show 0 ≤ 2*k*r by positivity))
    (mem_Ici.mpr (show 0 ≤ 2*k*t by positivity)) hc
  have u : r = t := mul_left_cancel₀ (by positivity : (2:ℝ)*k ≠ 0) i
  subst t
  have v : (1-(3*d-1)/(1+d))*(a-b) = 0 := by linear_combination hf - he
  have lt : (3*d-1)/(1+d) < 1 := by
    rw [div_lt_iff₀ (by positivity)]
    linarith
  exact (mul_ne_zero (sub_pos.mpr lt).ne' (sub_ne_zero.mpr hab)) v

/- A finite weighted list grouped by repeated endpoints (diagonal) and
   unordered pairs. The constant in response is determined here.
   p not used as a pair has both coefficients zero. -/
noncomputable def spectrum (k : ℝ) (w : Finset ℝ)
    (l e : ℝ → ℝ) (i j A B c d : Finset ℝ → ℝ) (x : ℝ) :=
  (∑ a ∈ w, l a * transition k a a (e a) x) +
  ∑ p ∈ w.powerset,
    (A p * transition k (i p) (j p) (c p) x +
     B p * transition k (j p) (i p) (d p) x)

theorem expand_spectrum {k x : ℝ} (hk : 0 < k) (hx : 0 < x)
    (w : Finset ℝ) (hw : ∀ a ∈ w, 0 < a)
    (l e : ℝ → ℝ) (i j A B c d : Finset ℝ → ℝ)
    (hp : ∀ p ⊆ w, (A p = 0 ∧ B p = 0) ∨ (p = {i p, j p} ∧ i p ≠ j p)) :
    spectrum k w l e i j A B c d x =
      response k w (fun a => l a * (e a - 1)) (∑ p ∈ w.powerset, (A p+B p)) A B c d x := by
  let t := ∑ a ∈ w, l a * (e a - 1) / den k a x
  have diag : (∑ a ∈ w, l a * transition k a a (e a) x) = t := by
    apply Finset.sum_congr rfl
    intro a ha
    rw [transition_equal (add_pos hx (hw _ ha)), mul_div_assoc]
  let g := fun p => if p = (∅ : Finset ℝ) then (0 : ℝ)
    else shape k p (A p) (B p) (c p) (d p) x / oddProd k p x
  let b := ∑ p ∈ w.powerset, (A p+B p)
  have eq : response k w (fun a => l a * (e a - 1)) b A B c d x =
      b + t + ∑ p ∈ w.powerset, g p := by
    have simple : (∑ p ∈ w.powerset, if p = ∅ then b+t else 0) = b+t := by
      simp
    rw [response, ← simple, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro p _
    dsimp only [g]
    split
    · simp [diagonal, t]
    · simp
  rw [spectrum, diag, eq, add_comm b t, add_assoc]
  congr 1
  dsimp only [b]
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro p hs
  have sub := Finset.mem_powerset.mp hs
  rcases hp p sub with h | ⟨h,ne⟩
  · simp [h.1, h.2, g, shape]
  · have u : i p ∈ p := (congrArg (fun s => i p ∈ s) h).mpr (by simp)
    have v : j p ∈ p := (congrArg (fun s => j p ∈ s) h).mpr (by simp)
    have pn : p ≠ ∅ := Finset.nonempty_iff_ne_empty.mp ⟨_,u⟩
    rw [transition_pair hk (add_pos hx (hw _ (sub u))) (add_pos hx (hw _ (sub v))) ne]
    dsimp only [g]
    rw [if_neg pn]
    exact congrArg (fun s => (A p+B p) + shape k s (A p) (B p) (c p) (d p) x /
      oddProd k s x) h.symm

theorem finite_spectrum_independence {k z : ℝ} (hk : 0 < k) (hz : 0 < z)
    (w : Finset ℝ) (hw : ∀ a ∈ w, 0 < a)
    (l e : ℝ → ℝ) (i j A B c d : Finset ℝ → ℝ)
    (hp : ∀ p ⊆ w, (A p = 0 ∧ B p = 0) ∨ (p = {i p, j p} ∧ i p ≠ j p))
    (hc : ∀ p ⊆ w, p.Nonempty → c p ≠ d p)
    (hl : ∀ a ∈ w, 1 < e a)
    (he : ∀ᶠ x in 𝓝 z, spectrum k w l e i j A B c d x = 0) :
    (∀ a ∈ w, l a = 0) ∧ ∀ p ⊆ w, A p = 0 ∧ B p = 0 := by
  have vanish := response_independence hk hz w hw (fun a => l a * (e a - 1))
    (∑ p ∈ w.powerset, (A p+B p)) A B c d hc (by
      filter_upwards [he, lt_mem_nhds hz] with x hx hx0
      rwa [← expand_spectrum hk hx0 w hw l e i j A B c d hp])
  constructor
  · exact fun a ha => (mul_eq_zero.mp (vanish.1.2 a ha)).resolve_right (sub_pos.mpr (hl a ha)).ne'
  · intro p hs
    rcases hp p hs with h | h
    · exact h
    · exact vanish.2 p hs ⟨i p,(congrArg (fun s => i p ∈ s) h.1).mpr (by simp)⟩

#print axioms shifted_sqrt
#print axioms bundle_analytic
#print axioms bundle_insert
#print axioms continue_zero
#print axioms separate_min
#print axioms radical_independence
#print axioms part_analytic
#print axioms part_cosh
#print axioms part_sinh
#print axioms evenC_analytic
#print axioms oddH_analytic
#print axioms den_analytic
#print axioms evenC_eq
#print axioms oddH_eq
#print axioms den_eq
#print axioms den_pos
#print axioms oddH_pos
#print axioms polynomial_analytic
#print axioms clear_diagonal
#print axioms diagonal_independence
#print axioms evenProd_mono
#print axioms shape_independence
#print axioms envelope_analytic
#print axioms clear_edge
#print axioms response_independence
#print axioms transition_one
#print axioms transition_equal
#print axioms transition_pair
#print axioms c_nontrivial
#print axioms orientation
#print axioms orientation_ne
#print axioms expand_spectrum
#print axioms finite_spectrum_independence

end SpectrumRecovery
