import Mathlib

open Complex Matrix

theorem B1 {ι : Type*} [Fintype ι] (a b : ι → ℂ) (d : ℝ)
    (ha : ∑ i, Complex.normSq (a i) = d) (hb : ∑ i, Complex.normSq (b i) = d) :
    (∑ i, star (a i) * b i) = (d : ℂ) ↔ a = b := by
  constructor
  · intro h
    have hre : (∑ i, (star (a i) * b i).re) = d := by
      have := congrArg Complex.re h
      simpa [Complex.re_sum] using this
    have key : ∀ i, Complex.normSq (a i - b i)
        = Complex.normSq (a i) + Complex.normSq (b i) - 2 * (star (a i) * b i).re := by
      intro i
      rw [Complex.normSq_sub]
      have : (a i * (starRingEnd ℂ) (b i)).re = (star (a i) * b i).re := by
        simp [Complex.mul_re]
      rw [this]
    have hsum : ∑ i, Complex.normSq (a i - b i) = 0 := by
      simp_rw [key]
      rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, ha, hb, hre]
      ring
    have hz := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => Complex.normSq_nonneg _)).mp hsum
    funext i
    have := hz i (Finset.mem_univ i)
    rw [Complex.normSq_eq_zero, sub_eq_zero] at this
    exact this
  · rintro rfl
    rw [← ha]
    push_cast
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [Complex.normSq_eq_conj_mul_self]
    rfl

theorem C1 (ψu ψv g : ℂ) :
    Complex.normSq (ψu + g * ψv)
      = Complex.normSq ψu + Complex.normSq g * Complex.normSq ψv
        + 2 * (star ψu * g * ψv).re := by
  simp only [Complex.normSq_apply, Complex.add_re, Complex.add_im, Complex.mul_re,
    Complex.mul_im, Complex.star_def, Complex.conj_re, Complex.conj_im]
  ring

theorem C2 (Δ : ℂ) : Δ ≠ 0 → (Δ.re ≠ 0 ∨ (Complex.I * Δ).re ≠ 0) := by
  intro h
  by_contra hc
  push_neg at hc
  obtain ⟨h1, h2⟩ := hc
  simp at h2
  exact h (Complex.ext h1 h2)

/-- Key step: two columns whose supports share exactly one row are not orthogonal. -/
theorem O1_key {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℂ)
    (j j' : Fin n) (r : Fin m)
    (hone : Finset.univ.filter (fun i => A i j ≠ 0) ∩ Finset.univ.filter (fun i => A i j' ≠ 0)
      = {r}) :
    (Aᴴ * A) j j' ≠ 0 := by
  have hr : r ∈ Finset.univ.filter (fun i => A i j ≠ 0) ∩
      Finset.univ.filter (fun i => A i j' ≠ 0) := by rw [hone]; simp
  simp only [Finset.mem_inter, Finset.mem_filter, Finset.mem_univ, true_and] at hr
  rw [Matrix.mul_apply]
  simp only [Matrix.conjTranspose_apply]
  rw [Finset.sum_eq_single r]
  · exact mul_ne_zero (by simpa using hr.1) hr.2
  · intro i _ hi
    by_contra hne
    have hb : i ∈ Finset.univ.filter (fun i => A i j ≠ 0) ∩
        Finset.univ.filter (fun i => A i j' ≠ 0) := by
      simp only [Finset.mem_inter, Finset.mem_filter, Finset.mem_univ, true_and]
      constructor
      · intro h0; apply hne; simp [h0]
      · intro h0; apply hne; simp [h0]
    rw [hone] at hb
    exact hi (Finset.mem_singleton.mp hb)
  · simp

theorem O1 (n : ℕ) (hn : Odd n) :
    ¬ ∃ A : Matrix (Fin n) (Fin n) ℂ,
      (∀ j, (Finset.univ.filter (fun i => A i j ≠ 0)).card = 2) ∧
      (∀ i j, A i j ≠ 0 → Complex.normSq (A i j) = 1) ∧
      Aᴴ * A = 2 • 1 := by
  rintro ⟨A, hcol, hunit, hA⟩
  classical
  -- each nonzero entry times its conjugate is 1
  have hent : ∀ i j, A i j * star (A i j) = if A i j ≠ 0 then 1 else 0 := by
    intro i j
    by_cases h : A i j = 0
    · simp [h]
    · simp only [ne_eq, h, not_false_eq_true, if_true]
      rw [Complex.star_def, Complex.mul_conj, hunit i j h]; simp
  -- rows: A * Aᴴ = 2 • 1
  have hB : ((1/2 : ℂ) • Aᴴ) * A = 1 := by
    rw [Matrix.smul_mul, hA]
    ext i j
    simp only [Matrix.smul_apply, Matrix.one_apply, smul_eq_mul]
    split_ifs <;> simp
  have hB' : A * ((1/2 : ℂ) • Aᴴ) = 1 := Matrix.mul_eq_one_comm.mp hB
  have hrow : ∀ i, (Finset.univ.filter (fun j => A i j ≠ 0)).card = 2 := by
    intro i
    have h1 := congrFun (congrFun hB' i) i
    rw [Matrix.mul_apply, Matrix.one_apply_eq] at h1
    simp only [Matrix.smul_apply, Matrix.conjTranspose_apply, smul_eq_mul] at h1
    have h2 : ∑ j, A i j * star (A i j) = 2 := by
      have : ∑ j, A i j * (1/2 * star (A i j)) = (1/2) * ∑ j, A i j * star (A i j) := by
        rw [Finset.mul_sum]; refine Finset.sum_congr rfl (fun j _ => by ring)
      rw [this] at h1
      linear_combination 2 * h1
    simp_rw [hent] at h2
    rw [Finset.sum_boole] at h2
    exact_mod_cast h2
  set S : Fin n → Finset (Fin n) := fun j => Finset.univ.filter (fun i => A i j ≠ 0) with hS
  -- orthogonality of distinct columns
  have horth : ∀ j j', j ≠ j' → (Aᴴ * A) j j' = 0 := by
    intro j j' h
    rw [hA]; simp [Matrix.one_apply_ne h]
  -- sharing a row forces equal supports
  have hsame : ∀ j j' r, j ≠ j' → A r j ≠ 0 → A r j' ≠ 0 → S j = S j' := by
    intro j j' r hjj hrj hrj'
    have hrI : r ∈ S j ∩ S j' := by simp [hS, hrj, hrj']
    have hle : (S j ∩ S j').card ≤ 2 := by
      calc (S j ∩ S j').card ≤ (S j).card := Finset.card_le_card Finset.inter_subset_left
        _ = 2 := hcol j
    have hpos : 1 ≤ (S j ∩ S j').card := Finset.card_pos.mpr ⟨r, hrI⟩
    rcases (show (S j ∩ S j').card = 1 ∨ (S j ∩ S j').card = 2 by omega) with h1 | h2
    · exfalso
      obtain ⟨r', hr'⟩ := Finset.card_eq_one.mp h1
      exact O1_key A j j' r' hr' (horth j j' hjj)
    · have e1 : S j ∩ S j' = S j :=
        Finset.eq_of_subset_of_card_le Finset.inter_subset_left (by rw [h2, hcol j])
      have e2 : S j ∩ S j' = S j' :=
        Finset.eq_of_subset_of_card_le Finset.inter_subset_right (by rw [h2, hcol j'])
      rw [← e1, e2]
  -- existence of a partner
  have hex : ∀ j, ∃ j', j' ≠ j ∧ S j' = S j := by
    intro j
    obtain ⟨r, hr⟩ : (S j).Nonempty := by
      rw [← Finset.card_pos, hcol j]; norm_num
    have hrj : A r j ≠ 0 := by simpa [hS] using hr
    obtain ⟨x, y, hxy, hR⟩ := Finset.card_eq_two.mp (hrow r)
    have hjR : j ∈ Finset.univ.filter (fun k => A r k ≠ 0) := by simp [hrj]
    rw [hR] at hjR
    have hxR : x ∈ Finset.univ.filter (fun k => A r k ≠ 0) := by rw [hR]; simp
    have hyR : y ∈ Finset.univ.filter (fun k => A r k ≠ 0) := by rw [hR]; simp
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hxR hyR
    rcases Finset.mem_insert.mp hjR with h | h
    · subst h
      exact ⟨y, hxy.symm, (hsame _ _ r hxy hxR hyR).symm⟩
    · rw [Finset.mem_singleton] at h
      subst h
      exact ⟨x, hxy, (hsame _ _ r hxy.symm hyR hxR).symm⟩
  -- uniqueness of a partner
  have huniq : ∀ j j1 j2, j1 ≠ j → S j1 = S j → j2 ≠ j → S j2 = S j → j1 = j2 := by
    intro j j1 j2 h1 e1 h2 e2
    rcases eq_or_ne j1 j2 with h12 | h12
    · exact h12
    exfalso
    obtain ⟨r, hr⟩ : (S j).Nonempty := by
      rw [← Finset.card_pos, hcol j]; norm_num
    have hr1 : r ∈ S j1 := e1 ▸ hr
    have hr2 : r ∈ S j2 := e2 ▸ hr
    have hsub : ({j, j1, j2} : Finset (Fin n)) ⊆ Finset.univ.filter (fun k => A r k ≠ 0) := by
      intro k hk
      simp only [Finset.mem_insert, Finset.mem_singleton] at hk
      rcases hk with rfl | rfl | rfl
      · simpa [hS] using hr
      · simpa [hS] using hr1
      · simpa [hS] using hr2
    have hc := Finset.card_le_card hsub
    rw [hrow r, Finset.card_insert_of_not_mem (by simp [Ne.symm h1, Ne.symm h2]),
      Finset.card_pair h12] at hc
    omega
  let p : Fin n → Fin n := fun j => Classical.choose (hex j)
  have hp : ∀ j, p j ≠ j ∧ S (p j) = S j := fun j => Classical.choose_spec (hex j)
  have hinv : Function.Involutive p := by
    intro j
    have a := hp (p j)
    have b := hp j
    exact huniq (p j) (p (p j)) j a.1 a.2 (Ne.symm b.1) b.2.symm
  have h2 : (Function.Involutive.toPerm p hinv) ^ 2 ^ 1 = 1 := by
    ext j; simp [sq, hinv j]
  haveI : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  have hndvd : ¬ 2 ∣ Fintype.card (Fin n) := by
    rw [Fintype.card_fin]; exact Nat.odd_iff.mp hn |> fun h => by omega
  obtain ⟨j, hj⟩ := Equiv.Perm.exists_fixed_point_of_prime hndvd h2
  exact (hp j).1 hj


/-- Control on the meaning of `2 • 1` in O1's statement. -/
example : (2 • 1 : Matrix (Fin 2) (Fin 2) ℂ) = !![2, 0; 0, 2] := by
  ext i j; fin_cases i <;> fin_cases j <;> simp

#print axioms B1
#print axioms C1
#print axioms C2
#print axioms O1_key
#print axioms O1
