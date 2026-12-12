import Mathlib

namespace JointAudit
open Finset

/-- Opposite block growth plus the incoming recycling flux. -/
theorem rates (m u f o : ℝ) (hu : 0 ≤ u) (hm : u ≤ m)
    (h : (f ≤ m ∧ o ≤ 1.1*u) ∨ (f ≤ m/537 ∧ o ≤ 2*u)) :
    o+f ≤ (m-u) + 2.1*u := by
  rcases h with ⟨a,b⟩ | ⟨a,b⟩ <;> linarith

theorem small_exp : Real.exp (21/20) < 3 := by
  have a := Real.add_one_le_exp (-((21:ℝ)/400))
  rw [Real.exp_neg] at a
  have b : Real.exp (21/400) ≤ 400/379 := by
    have h := (le_inv_comm₀ (by norm_num) (by positivity)).mp a
    norm_num at h
    linarith
  have c := pow_le_pow_left₀ (Real.exp_pos _).le b 20
  rw [← Real.exp_nat_mul] at c
  norm_num at c
  linarith

/-- Scalar comparison endpoint after the integrating-factor bound. -/
theorem opposite (m u h : ℝ) (hm : 0 < m) (hg : u ≤ m)
    (hu : 2.1*u ≤ (m-u)*(Real.exp (2.1*h)-1)) (hh : h ≤ 1/2) :
    u < m/2 := by
  have e : Real.exp (2.1*h) ≤ 3 := le_trans
    (Real.exp_le_exp.mpr (show 2.1*h ≤ 21/20 by linarith)) small_exp.le
  nlinarith

def target (m u c x y : ℝ) := x + m*(x-c) + u*(y-x)

theorem low (m u c x y : ℝ) (hm : 0 < m) (hu : 0 ≤ u) (hh : u < m/2)
    (hy : y ≤ 1) (h : 0 ≤ target m u c x y) (hx : x = 0) : c < 1/2 := by
  subst x
  unfold target at h
  by_contra! hc
  nlinarith

theorem high (m u c x y : ℝ) (hm : 0 < m) (hu : 0 ≤ u) (hh : u < m/2)
    (hy : 0 ≤ y) (h : target m u c x y ≤ 1) (hx : x = 1) : 1/2 < c := by
  subst x
  unfold target at h
  by_contra! hc
  nlinarith

/-- a,c are the equal-bit vertices and b,d the unequal-bit vertices.
    The two unequal-bit rows share the same weighted center q. -/
theorem square (a b c d q : ℝ) (hb : b ∈ Set.Icc (0:ℝ) 1) (hd : d ∈ Set.Icc (0:ℝ) 1)
    (mn : a=0 ∨ c=0 ∨ b=0 ∨ d=0) (mx : a=1 ∨ c=1 ∨ b=1 ∨ d=1)
    (el : (a=0 ∨ c=0) → (b+d)/2 < 1/2)
    (eh : (a=1 ∨ c=1) → 1/2 < (b+d)/2)
    (ol : (b=0 ∨ d=0) → q < 1/2) (oh : (b=1 ∨ d=1) → 1/2 < q) :
    False := by
  rcases hb with ⟨hb0,hb1⟩
  rcases hd with ⟨hd0,hd1⟩
  by_cases h : a=0 ∨ c=0
  · have t := el h
    rcases mx with e | e | e | e
    · exact (lt_asymm t (eh (.inl e)))
    · exact (lt_asymm t (eh (.inr e)))
    · linarith
    · linarith
  have t : b=0 ∨ d=0 := by tauto
  have w := ol t
  by_cases m : a=1 ∨ c=1
  · have k := eh m
    rcases t with e | e <;> linarith
  have u : b=1 ∨ d=1 := by tauto
  exact lt_asymm w (oh u)

/-- Pivot extraction. A first nonzero input block is detected before any later
    block can contribute. This is the triangular part of the dimension proof. -/
theorem triangular {n : ℕ} {V : Type} [AddCommGroup V] [Module ℝ V]
    [FiniteDimensional ℝ V] (v : Fin n × Fin 3 → V)
    (p : Fin n × Fin 3 → V →ₗ[ℝ] ℝ)
    (diag : ∀ i j : Fin n × Fin 3, i.1 = j.1 → p i (v j) = if i = j then 1 else 0)
    (later : ∀ i j : Fin n × Fin 3, i.1 < j.1 → p i (v j) = 0) :
    n * 3 ≤ Module.finrank ℝ V := by
  have hi : LinearIndependent ℝ v := by
    rw [Fintype.linearIndependent_iff]
    intro g hg
    by_contra! he
    obtain ⟨k,hk⟩ := he
    let s := univ.filter fun i => g i ≠ 0
    have hs : s.Nonempty := ⟨k, by simp [s,hk]⟩
    obtain ⟨i,hi,hmin⟩ := exists_min_image s Prod.fst hs
    have hne : g i ≠ 0 := (mem_filter.mp hi).2
    have e := congrArg (p i) hg
    rw [map_sum, map_zero, sum_eq_single i] at e
    · simp [map_smul,diag i i rfl] at e
      exact hne e
    · intro j _ hji
      rw [map_smul]
      by_cases z : g j = 0
      · simp [z]
      have hle : i.1 ≤ j.1 := hmin j (mem_filter.mpr ⟨mem_univ _,z⟩)
      rcases hle.eq_or_lt with h | h
      · simp [diag i j h,Ne.symm hji]
      · simp [later i j h]
    · simp
  simpa using hi.fintype_card_le_finrank

theorem finite_bound (d : ℕ) (h : d*d + 203 ≥ 8191*3) : 157 ≤ d := by
  by_contra! he
  have hle : d ≤ 156 := by omega
  have := Nat.mul_le_mul hle hle
  omega

theorem no_repeat (d : ℕ) (h : d*d + 203 ≥ 4096*3) : 110 ≤ d := by
  by_contra! he
  have hle : d ≤ 109 := by omega
  have := Nat.mul_le_mul hle hle
  omega

/-- A stochastic output cannot match these four signed rows on a vector
    whose minimum is 0 and maximum is 1. Row order 00,11,01,10. -/
def fits (x y z : ℝ) : Prop := ∃ m u : ℝ, 0 < m ∧ 0 ≤ u ∧ u < m/2 ∧
    target m u z x y ∈ Set.Icc (0:ℝ) 1

theorem row_bounds {x y z : ℝ} (hy : y ∈ Set.Icc (0:ℝ) 1) (h : fits x y z) :
    (x = 0 → z < 1/2) ∧ (x = 1 → 1/2 < z) := by
  obtain ⟨m,u,hm,hu,hl,hv⟩ := h
  exact ⟨low m u z x y hm hu hl hy.2 hv.1,high m u z x y hm hu hl hy.1 hv.2⟩

theorem no_match (a b c d q : ℝ)
    (ha : a ∈ Set.Icc (0:ℝ) 1) (hb : b ∈ Set.Icc (0:ℝ) 1)
    (hc : c ∈ Set.Icc (0:ℝ) 1) (hd : d ∈ Set.Icc (0:ℝ) 1)
    (mn : a=0 ∨ c=0 ∨ b=0 ∨ d=0) (mx : a=1 ∨ c=1 ∨ b=1 ∨ d=1)
    (A : fits a c ((b+d)/2)) (B : fits b d q)
    (C : fits c a ((b+d)/2)) (D : fits d b q) : False := by
  obtain ⟨a₀,a₁⟩ := row_bounds hc A
  obtain ⟨b₀,b₁⟩ := row_bounds hd B
  obtain ⟨c₀,c₁⟩ := row_bounds ha C
  obtain ⟨d₀,d₁⟩ := row_bounds hb D
  exact square a b c d q hb hd mn mx (fun h => h.elim a₀ c₀) (fun h => h.elim a₁ c₁)
    (fun h => h.elim b₀ d₀) (fun h => h.elim b₁ d₁)

/-- A sampled path with unnormalized full-survival masses p k.
    Per-step loss bounds add even for different hidden states on each step. -/
theorem path_cost (n : ℕ) (p loss : ℕ → ℝ) (h0 : p 0 = 1)
    (hs : ∀ i < n, p i - p (i+1) ≤ loss i) :
    1 - p n ≤ ∑ i ∈ range n, loss i := by
  have h := sum_le_sum (s := range n) (f := fun i => p i - p (i+1)) (g := loss)
    (fun i hi => hs i (mem_range.mp hi))
  have tel (m : ℕ) : (∑ i ∈ range m, (p i - p (i+1))) = 1 - p m := by
    induction m with
    | zero => simp [h0]
    | succ k ih =>
      rw [sum_range_succ,ih]
      ring
  rw [tel] at h
  exact h

theorem speed (p k : ℝ) (hk : 0 ≤ k)
    (hu : p ≤ 6431394281/6561996800 + 1/100)
    (hl : 1 - p ≤ (27/5)^2 * k^2 / 8192) : 1.6679 < k := by
  nlinarith

#print axioms row_bounds
#print axioms no_match
#print axioms path_cost
#print axioms speed
#print axioms rates
#print axioms small_exp
#print axioms opposite
#print axioms low
#print axioms high
#print axioms square
#print axioms triangular
#print axioms finite_bound
#print axioms no_repeat
end JointAudit
