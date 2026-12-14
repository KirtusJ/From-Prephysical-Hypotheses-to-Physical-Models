import Mathlib

open Complex Finset

/-- CONTROL -/
theorem control_normSq : Complex.normSq (1 + Complex.I) = 2 := by
  norm_num [Complex.normSq_apply]

/-- L1 -/
theorem L1 (n : ℕ) (h u : Fin 2 → ℂ) :
    ∑ x : Fin n → Fin 2, (∏ i, star (h (x i))) * (∏ i, u (x i))
      = (∑ b, star (h b) * u b) ^ n := by
  simp_rw [← Finset.prod_mul_distrib]
  rw [← Fintype.prod_sum (fun (_ : Fin n) b => star (h b) * u b)]
  simp [Finset.prod_const]

/-- L2 -/
theorem L2 (w : ℂ) :
    let h : Fin 2 → ℂ := ![1 / ((Real.sqrt 2 : ℝ) : ℂ), 1 / ((Real.sqrt 2 : ℝ) : ℂ)]
    let u : Fin 2 → ℂ := ![1 / ((Real.sqrt 2 : ℝ) : ℂ), w / ((Real.sqrt 2 : ℝ) : ℂ)]
    ∑ b, star (h b) * u b = (1 + w) / 2 := by
  intro h u
  have hs : ((Real.sqrt 2 : ℝ) : ℂ) * ((Real.sqrt 2 : ℝ) : ℂ) = 2 := by
    rw [← Complex.ofReal_mul, Real.mul_self_sqrt (by norm_num)]; norm_num
  have hne : ((Real.sqrt 2 : ℝ) : ℂ) ≠ 0 := by
    rw [Complex.ofReal_ne_zero]; positivity
  simp only [h, u, Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.head_cons, star_div₀, star_one, Complex.star_def, Complex.conj_ofReal]
  rw [map_div₀, map_one, Complex.conj_ofReal, div_mul_div_comm, div_mul_div_comm, hs]; ring

/-- L3 -/
theorem L3 {ι : Type*} [Fintype ι] (a b : ι → ℂ)
    (ha : ∑ i, Complex.normSq (a i) = 1) (hb : ∑ i, Complex.normSq (b i) = 1) :
    ∑ i, Complex.normSq ((a i + b i) / 2) = (1 + (∑ i, star (a i) * b i).re) / 2 := by
  have key : ∀ i, Complex.normSq ((a i + b i) / 2)
      = (Complex.normSq (a i) + Complex.normSq (b i) + 2 * (star (a i) * b i).re) / 4 := by
    intro i
    rw [Complex.normSq_div, Complex.normSq_add]
    have h2 : Complex.normSq 2 = 4 := by norm_num [Complex.normSq_apply]
    rw [h2]
    simp [Complex.mul_re]
  simp_rw [key, Complex.re_sum]
  rw [← Finset.sum_div, Finset.sum_add_distrib, Finset.sum_add_distrib, ha, hb,
    ← Finset.mul_sum]
  ring

/-- L4, partial form: Re(ov^n) = cos(π/N)^n * cos(nπ/N). -/
theorem L4_re (N n : ℕ) :
    (((1 + Complex.exp (2 * Real.pi * Complex.I / N)) / 2) ^ n).re
      = Real.cos (Real.pi / N) ^ n * Real.cos (n * Real.pi / N) := by
  have hov : (1 + Complex.exp (2 * Real.pi * Complex.I / N)) / 2
      = Complex.exp ((Real.pi / N : ℝ) * Complex.I) * (Real.cos (Real.pi / N) : ℂ) := by
    have e1 : Complex.exp ((Real.pi / N : ℝ) * Complex.I) * Complex.exp ((Real.pi / N : ℝ) * Complex.I)
        = Complex.exp (2 * Real.pi * Complex.I / N) := by
      rw [← Complex.exp_add]; congr 1; push_cast; ring
    have e2 : Complex.exp ((Real.pi / N : ℝ) * Complex.I) * Complex.exp (-((Real.pi / N : ℝ) : ℂ) * Complex.I)
        = 1 := by
      rw [← Complex.exp_add]; simp
    rw [Complex.ofReal_cos, Complex.cos]
    linear_combination (-1/2 : ℂ) * e1 + (-1/2 : ℂ) * e2
  rw [hov, mul_pow, ← Complex.exp_nat_mul, ← Complex.ofReal_pow]
  have : (n : ℂ) * ((Real.pi / N : ℝ) * Complex.I) = ((n * Real.pi / N : ℝ)) * Complex.I := by
    push_cast; ring
  rw [this, Complex.exp_mul_I, ← Complex.ofReal_cos, ← Complex.ofReal_sin, Complex.re_mul_ofReal]
  simp only [Complex.add_re, Complex.ofReal_re, Complex.mul_re, Complex.I_re, Complex.I_im,
    Complex.ofReal_im]
  ring

/-- integer lemma: ∃ k, 2n = (2k+1)N ↔ Even N ∧ n % N = N/2 (N ≥ 1). -/
theorem odd_mult_iff (N n : ℕ) (hN : 1 ≤ N) :
    (∃ k : ℤ, (2 * n : ℤ) = (2 * k + 1) * N) ↔ (Even N ∧ n % N = N / 2) := by
  constructor
  · rintro ⟨k, hk⟩
    have hev : Even ((N : ℤ)) := by
      have h1 : Even ((2 * k + 1) * (N : ℤ)) := ⟨n, by linarith⟩
      rcases Int.even_mul.mp h1 with h | h
      · exfalso; exact (Int.not_even_iff_odd.mpr ⟨k, rfl⟩) h
      · exact h
    have hevN : Even N := by exact_mod_cast hev
    obtain ⟨m, rfl⟩ := hevN
    refine ⟨⟨m, rfl⟩, ?_⟩
    have hm : 1 ≤ m := by omega
    have hn : (n : ℤ) = (2 * k + 1) * m := by push_cast at hk; linarith
    have hk0 : 0 ≤ k := by
      by_contra hc
      push_neg at hc
      have : (2 * k + 1) * (m : ℤ) < 0 := by
        apply mul_neg_of_neg_of_pos <;> omega
      omega
    lift k to ℕ using hk0
    have hn' : n = m + (m + m) * k := by
      have : (n : ℤ) = m + (m + m) * k := by rw [hn]; ring
      exact_mod_cast this
    rw [hn', Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by omega)]
    omega
  · rintro ⟨⟨m, rfl⟩, hmod⟩
    refine ⟨((n / (m + m) : ℕ) : ℤ), ?_⟩
    have := Nat.div_add_mod n (m + m)
    have hm2 : (m + m) / 2 = m := by omega
    rw [hm2] at hmod
    rw [hmod] at this
    have : (n : ℤ) = (m + m) * ((n / (m + m) : ℕ) : ℤ) + m := by exact_mod_cast this.symm
    generalize n / (m + m) = q at this ⊢
    rw [this]; push_cast; ring

/-- L4 -/
theorem L4 (N n : ℕ) (hN : 2 ≤ N) :
    (((1 + Complex.exp (2 * Real.pi * Complex.I / N)) / 2) ^ n).re = 0
      ↔ (N = 2 ∧ 0 < n) ∨ (Even N ∧ n % N = N / 2) := by
  rw [L4_re, mul_eq_zero, pow_eq_zero_iff', ← odd_mult_iff N n (by omega)]
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hpi := Real.pi_pos
  apply or_congr
  · rw [Real.cos_eq_zero_iff]
    constructor
    · rintro ⟨⟨k, hk⟩, hn⟩
      refine ⟨?_, Nat.pos_of_ne_zero hn⟩
      have h2 : (2 : ℝ) = (2 * k + 1) * N := by
        field_simp at hk
        nlinarith
      have h2' : (2 : ℤ) = (2 * k + 1) * N := by exact_mod_cast h2
      have hk0 : 0 ≤ k := by
        by_contra hc; push_neg at hc
        have : (2 * k + 1) * (N : ℤ) < 0 := by
          apply mul_neg_of_neg_of_pos <;> omega
        omega
      have hk1 : k = 0 := by
        by_contra hc
        have : 3 * (N : ℤ) ≤ (2 * k + 1) * N := by
          apply mul_le_mul_of_nonneg_right <;> omega
        omega
      subst hk1
      omega
    · rintro ⟨rfl, hn⟩
      exact ⟨⟨0, by push_cast; ring⟩, by omega⟩
  · rw [Real.cos_eq_zero_iff]
    constructor
    · rintro ⟨k, hk⟩
      refine ⟨k, ?_⟩
      have h2 : (2 * n : ℝ) = (2 * k + 1) * N := by
        field_simp at hk
        nlinarith
      exact_mod_cast h2
    · rintro ⟨k, hk⟩
      refine ⟨k, ?_⟩
      have h2 : (2 * n : ℝ) = (2 * k + 1) * N := by exact_mod_cast hk
      field_simp
      nlinarith

#print axioms control_normSq
#print axioms L1
#print axioms L2
#print axioms L3
#print axioms L4_re
#print axioms odd_mult_iff
#print axioms L4
