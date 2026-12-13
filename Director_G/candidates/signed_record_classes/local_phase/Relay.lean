import Mathlib

namespace Relay

noncomputable def f (t c : ℝ) : ℝ := 2*(t*c)^2 / (1+(t*c)^4)
noncomputable def corr (t : ℝ) : ℕ → ℝ
  | 0 => t
  | n+1 => f t (corr t n)

theorem range_f (t c : ℝ) : 0 ≤ f t c ∧ f t c ≤ 1 := by
  unfold f
  refine ⟨by positivity, (div_le_iff₀ (by positivity : 0 < 1+(t*c)^4)).mpr ?_⟩
  linarith only [sq_nonneg (1-(t*c)^2)]

theorem range_corr {t : ℝ} (ht : 0 ≤ t) (ht' : t ≤ 1) (n : ℕ) :
    0 ≤ corr t n ∧ corr t n ≤ 1 := by
  cases n with
  | zero => exact ⟨ht,ht'⟩
  | succ n => exact range_f t (corr t n)

theorem increasing {t c s d : ℝ} (h : 0 ≤ t*c) (h' : t*c ≤ s*d)
    (h'' : s*d ≤ 1) : f t c ≤ f s d := by
  have ha := pow_le_pow_left₀ h h' 2
  have hb : (t*c)^2 * (s*d)^2 ≤ 1 := by
    rw [← mul_pow]
    have hs := le_trans h h'
    have hx : (t*c)*(s*d) ≤ 1 := mul_le_one₀ (h'.trans h'') hs h''
    simpa using pow_le_pow_left₀ (mul_nonneg h hs) hx 2
  unfold f
  apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
  linarith only [mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb)]

/-- u = 3^(-1/4). The critical bond correlation is 2u^3. -/
theorem supporting (x u : ℝ) (hu : 0 < u) (he : 3*u^4 = 1) :
    2*(2*u^3)*x ≤ 1+x^4 := by
  have hn : 0 ≤ (x-u)^2 * ((x+u)^2 + 2*u^2) := by positivity
  linarith only [he,hn]

theorem subcritical {t u : ℝ} (hu : 0 < u) (he : 3*u^4 = 1)
    (ht : 0 ≤ t) (ht' : t ≤ 1) (n : ℕ) :
    corr t n ≤ (t / (2*u^3))^n * t := by
  induction n with
  | zero => simp [corr]
  | succ n ih =>
    have hc := (range_corr ht ht' n).1
    rw [corr, pow_succ', mul_assoc]
    refine le_trans ?_ (mul_le_mul_of_nonneg_left ih (by positivity : 0 ≤ t/(2*u^3)))
    unfold f
    rw [div_mul_eq_mul_div]
    apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
    linarith only [mul_le_mul_of_nonneg_left (supporting (t*corr t n) u hu he)
      (mul_nonneg ht hc)]

theorem decay {t u : ℝ} (hu : 0 < u) (he : 3*u^4 = 1)
    (ht : 0 ≤ t) (ht' : t ≤ 1) (hsub : t < 2*u^3) :
    Filter.Tendsto (corr t) Filter.atTop (nhds 0) := by
  have hlim := (tendsto_pow_atTop_nhds_zero_of_lt_one
    (by positivity : 0 ≤ t/(2*u^3)) ((div_lt_one (by positivity)).mpr hsub)).mul_const t
  rw [zero_mul] at hlim
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds hlim
    (fun n => (range_corr ht ht' n).1) (subcritical hu he ht ht')

theorem persist {t u : ℝ} (hu : 0 < u) (he : 3*u^4 = 1)
    (hcrit : 2*u^3 ≤ t) (ht : t ≤ 1) (n : ℕ) :
    3*u^2/2 ≤ corr t n := by
  have hlo : (3:ℝ)/4 ≤ u := by
    by_contra! hn
    have := pow_le_pow_left₀ hu.le hn.le 4
    linarith only [this,he]
  have hct : 3*u^2/2 ≤ 2*u^3 := by
    linarith only [mul_le_mul_of_nonneg_right hlo (sq_nonneg u)]
  have hfix : f (2*u^3) (3*u^2/2) = 3*u^2/2 := by
    have hx : 2*u^3*(3*u^2/2) = u := by
      linarith only [congrArg (fun v : ℝ => v*u) he]
    unfold f
    rw [hx]
    apply (div_eq_iff (by positivity)).mpr
    linarith only [congrArg (fun v : ℝ => v*u^2) he]
  induction n with
  | zero => exact hct.trans hcrit
  | succ n ih =>
    have hc := range_corr (by linarith [sq_nonneg u] : 0 ≤ t) ht n
    rw [corr]
    exact hfix.ge.trans (increasing (by positivity)
      (mul_le_mul hcrit ih (by positivity) (by linarith [sq_nonneg u]))
      (mul_le_one₀ ht hc.1 hc.2))

theorem example_floor (n : ℕ) : (9:ℝ)/10 ≤ corr (9/10) n := by
  induction n with
  | zero => exact le_rfl
  | succ n ih =>
    have hc := range_corr (by norm_num : (0:ℝ) ≤ 9/10) (by norm_num) n
    rw [corr]
    exact le_trans (by norm_num [f] : (9:ℝ)/10 ≤ f (9/10) (9/10))
      (increasing (by norm_num) (mul_le_mul_of_nonneg_left ih (by norm_num))
        (mul_le_one₀ (by norm_num) hc.1 hc.2))

#print axioms decay
#print axioms persist
#print axioms example_floor
end Relay
