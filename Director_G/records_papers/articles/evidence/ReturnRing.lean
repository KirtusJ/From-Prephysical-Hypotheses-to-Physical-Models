import Mathlib

namespace ReturnRing
open Real
noncomputable section

/-- The actual angle is x π/2. -/
def Light (x : ℝ) (k : ℕ) := ∃ z : ℤ, (k:ℝ)*x = 2*(z:ℝ)+1

theorem read (x : ℝ) (n : ℕ) :
    cos ((n:ℝ)*x*π/2) = 0 ↔ Light x n := by
  rw [Real.cos_eq_zero_iff]
  unfold Light
  exact exists_congr fun z => by
    rw [div_left_inj' (by norm_num : (2:ℝ) ≠ 0), mul_left_inj' Real.pi_ne_zero]

/-- One cell cannot light at two laps in an even ratio. -/
theorem even_ratio {x : ℝ} {k : ℕ} (h : Light x k) (d : ℕ) :
    ¬ Light x (k*(2*d)) := by
  obtain ⟨z,hz⟩ := h
  rintro ⟨w,hw⟩
  push_cast at hw
  rw [mul_right_comm, hz] at hw
  have c : (2*z+1)*(2*(d:ℤ)) = 2*w+1 := by exact_mod_cast hw
  have h : 2*((2*z+1)*d) = 2*w+1 := by rw [← c]; ring
  omega

theorem powers {x : ℝ} {i j : ℕ} (a : Light x (2^i)) (b : Light x (2^j)) :
    i = j := by
  have f : ∀ r s : ℕ, Light x (2^r) → Light x (2^s) → r < s → False := by
    intro r s u v t
    obtain ⟨k,h⟩ := Nat.exists_eq_add_of_le (show r+1 ≤ s by omega)
    rw [h, pow_add, pow_succ, mul_assoc] at v
    exact even_ratio u (2^k) v
  exact le_antisymm (le_of_not_gt (f j i b a)) (le_of_not_gt (f i j a b))

theorem one_three {x : ℝ} (a : Light x 1) : Light x 3 := by
  obtain ⟨z,hz⟩ := a
  refine ⟨3*z+1,?_⟩
  push_cast at *
  linarith

/-- Completed laps alone cannot include all m+1 powers. -/
theorem endpoints {m : ℕ} (x : Fin m → ℝ)
    (cover : ∀ i : Fin (m+1), ∃ j, Light (x j) (2^i.val)) : False := by
  choose f hf using cover
  have inj : Function.Injective f := by
    intro i j e
    exact Fin.ext (powers (e ▸ hf i : Light (x (f j)) (2^i.val)) (hf j))
  simpa using Fintype.card_le_of_injective _ inj

/-- If all m powers are covered, then only one cell is lit at 1,
    only one at 2, and only the first of these at 3. -/
theorem unavoidable {m : ℕ} (hm : 3 ≤ m) (x : Fin m → ℝ)
    (cover : ∀ i : Fin m, ∃ j, Light (x j) (2^i.val))
    (keep : ∀ k ∈ ({1,2} : Finset ℕ), ∀ p : ℕ, p ≤ m →
      ∃ j : Fin m, if j.val < p then Light (x j) (k+1) else Light (x j) k) : False := by
  choose f hf using cover
  have inj : Function.Injective f := by
    intro i j e
    exact Fin.ext (powers (e ▸ hf i : Light (x (f j)) (2^i.val)) (hf j))
  have sur := ((Fintype.bijective_iff_injective_and_card f).mpr ⟨inj,rfl⟩).2
  let i : Fin m := ⟨0, by omega⟩
  let j : Fin m := ⟨1, by omega⟩
  have unique : ∀ (r y : Fin m), Light (x y) (2^r.val) → y = f r := by
    intro r y z
    obtain ⟨s,rfl⟩ := sur y
    rw [show s = r from Fin.ext (powers (hf s) z)]
  have first : ∀ y, Light (x y) 1 → y = f i := fun y h => unique i y (by simpa [i] using h)
  have second : ∀ y, Light (x y) 2 → y = f j := fun y h => unique j y (by simpa [j] using h)
  have third : ∀ y, Light (x y) 3 → y = f i := by
    intro y h
    obtain ⟨s,rfl⟩ := sur y
    by_cases u : s.val = 0
    · rw [show s = i from Fin.ext u]
    · obtain ⟨n,hn⟩ := Nat.exists_eq_succ_of_ne_zero u
      have w := hf s
      rw [hn,pow_succ] at w
      obtain ⟨z,hz⟩ := w
      obtain ⟨v,hv⟩ := h
      push_cast at *
      have he : ((2:ℝ)^n*2)*(2*v+1) = 3*(2*z+1) := by
        rw [← hv, ← hz]; ring
      have h' : ((2:ℤ)^n*2)*(2*v+1) = 3*(2*z+1) := by exact_mod_cast he
      have e : 2*((2:ℤ)^n*(2*v+1)) = 3*(2*z+1) := by rw [← h']; ring
      omega
  have order : ∀ (a b : Fin m) (k : ℕ), k ∈ ({1,2} : Finset ℕ) →
      (∀ y, Light (x y) k → y = a) → (∀ y, Light (x y) (k+1) → y = b) →
      b.val ≤ a.val := by
    intro a b k hk ha hb
    obtain ⟨y,hy⟩ := keep k hk (a.val+1) a.isLt
    split at hy
    next e => rw [← hb y hy]; omega
    next e => rw [ha y hy] at e; omega
  have u := order _ _ 1 (by simp) first second
  have v := order _ _ 2 (by simp) second third
  have e := inj (Fin.ext (le_antisymm v u))
  have : (0:ℕ) = 1 := congrArg Fin.val e
  omega

/-- Every positive lap below 2^n is covered by a dyadic cell. -/
theorem dyadic (n k : ℕ) (hk : 0 < k) (h : k < 2^n) :
    ∃ i : ℕ, i < n ∧ Light (1 / (2:ℝ)^i) k := by
  induction n generalizing k with
  | zero => simp at h; omega
  | succ n ih =>
    rw [pow_succ] at h
    rcases Nat.even_or_odd k with ⟨t,ht⟩ | ⟨t,ht⟩
    · obtain ⟨i,hi,z,hz⟩ := ih t (by omega) (by omega)
      refine ⟨i+1, by omega,z,?_⟩
      rw [← hz, ht, pow_succ]
      push_cast
      field_simp
      ring
    · refine ⟨0,by omega,t,?_⟩
      rw [ht]
      push_cast
      ring

/-- Full orthogonal orbit bound for a returning device with cleaned workspace. -/
theorem orbit {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    [FiniteDimensional ℂ E] (v : ℕ → E) (T : ℕ)
    (norm : ∀ i, @inner ℂ E _ (v i) (v i) = 1)
    (shift : ∀ i j, i < j → @inner ℂ E _ (v i) (v j) = @inner ℂ E _ (v 0) (v (j-i)))
    (blank : ∀ k, 0 < k → k ≤ T → @inner ℂ E _ (v 0) (v k) = 0) :
    T+1 ≤ Module.finrank ℂ E := by
  have orth : ∀ i j, i < j → j ≤ T → @inner ℂ E _ (v i) (v j) = 0 := by
    intro i j l u
    rw [shift i j l, blank _ (by omega) (by omega)]
  have b : Orthonormal ℂ (fun i : Fin (T+1) => v i.val) := by
    rw [orthonormal_iff_ite]
    intro i j
    split
    next e => subst j; exact norm _
    next e =>
      rcases lt_or_gt_of_ne e with h | h
      · exact orth _ _ h (by omega)
      · rw [← inner_conj_symm, orth _ _ h (by omega), map_zero]
  simpa using b.linearIndependent.fintype_card_le_finrank

/-- After a partial sweep either a previously lit cell is still ahead
    or the next lit cell has already been visited. -/
theorem bridge {m : ℕ} (x : Fin m → ℝ) (k : ℕ) (i j : Fin m)
    (old : Light (x i) k) (fresh : Light (x j) (k+1)) (order : j.val ≤ i.val)
    (p : ℕ) : ∃ y : Fin m, if y.val < p then Light (x y) (k+1) else Light (x y) k := by
  by_cases h : j.val < p
  · exact ⟨j, by rw [if_pos h]; exact fresh⟩
  · exact ⟨i, by rw [if_neg (by omega : ¬ i.val < p)]; exact old⟩

/-- A nonwrapping counter with t trailing ones. H is the high prefix.
    During the descending sweep j low ones still await erasure. -/
theorem counter (H t j : ℕ) :
    let input := H*2^(t+1) + (2^t-1)
    let mid := (2*H+1)*2^t + (2^j-1)
    0 < mid ∧ mid = input+1+(2^j-1) ∧
      (j = t → mid = input + 2^t) ∧ (j = 0 → mid = input+1) := by
  have hp : 0 < 2^t := by positivity
  have e : (2*H+1)*2^t = H*2^(t+1)+2^t := by ring
  dsimp
  rw [e]
  constructor
  · omega
  constructor
  · omega
  constructor
  · intro h; subst j; omega
  · intro h; subst j; simp; omega

/-- Each individual wrap-free path of the perturbed low bit has
    nondecreasing label and speed at most two. -/
theorem low_step (q b c : ℕ) (hb : b ≤ 1) (hc : c ≤ 1) :
    2*q+b ≤ 2*(q+b)+c ∧ 2*(q+b)+c ≤ 2*q+b+2 ∧
    (2*(q+b)+c = 0 → 2*q+b = 0) := by omega

theorem lightcone (s : ℕ → ℕ) (z : s 0 = 0)
    (step : ∀ j, s j ≤ s (j+1) ∧ s (j+1) ≤ s j + 2) (n : ℕ) :
    s n ≤ 2*n ∧ (s n = 0 → ∀ j ≤ n, s j = 0) := by
  induction n with
  | zero => simp [z]
  | succ n ih =>
    have h := step n
    refine ⟨by omega,?_⟩
    intro e j hj
    by_cases u : j = n+1
    · rwa [u]
    · exact ih.2 (by omega) j (by omega)

/-- The post-erase inner product has only the common blank contribution.
    Equal diagonal magnitudes are supplied by the two-state unitary. -/
theorem erasure (a b : ℂ) (e : ‖b‖ = ‖a‖) :
    ‖star a * b‖ = ‖a‖^2 := by
  rw [norm_mul, norm_star, e, sq]

/-- A two-state step. The scalar premise follows from the reverse triangle
    inequality on the two terms contributing to the correct amplitude. -/
theorem angle_step (u v d : ℝ) (hu : 0 ≤ u) (hv : v ≤ π/2) (hd : 0 ≤ d)
    (amp : cos u * cos d - sin u * sin d ≤ cos v) :
    v ≤ u+d := by
  by_contra! h
  rw [← Real.cos_add] at amp
  exact (not_lt_of_ge amp)
    (Real.cos_lt_cos_of_nonneg_of_le_pi (by linarith) (by linarith [Real.pi_pos]) h)

theorem travel (r : ℕ → ℝ) (n : ℕ) (d : ℝ)
    (h : ∀ k, k < n → r (k+1) ≤ r k+d) :
    r n ≤ r 0 + n*d := by
  induction n with
  | zero => simp
  | succ n ih =>
    have a := ih (fun k hk => h k (by omega))
    push_cast
    linarith [h n (by omega)]

/-- Simultaneous two-ended certificate for a drifting sign. -/
theorem latch (r : ℕ → ℝ) (n j : ℕ) (d : ℝ)
    (init : r 0 = 0)
    (hr : ∀ k ≤ n, 0 ≤ r k ∧ r k ≤ π/2)
    (forward : ∀ k < n, r (k+1) ≤ r k + d)
    (back : ∀ k < n, r k ≤ r (k+1) + d) (hj : j ≤ n) :
    let cap := min (π/2) (min ((j:ℝ)*d) (r n + ((n-j:ℕ):ℝ)*d))
    (cos cap)^2 ≤ (cos (r j))^2 := by
  have f := travel r j d (fun k hk => forward k (by omega))
  rw [init, zero_add] at f
  have b := travel (fun i => r (n-i)) (n-j) d (by
    intro i hi
    dsimp
    have u := back (n-(i+1)) (by omega)
    rwa [show n-(i+1)+1 = n-i by omega] at u)
  dsimp at b
  rw [Nat.sub_sub_self hj] at b
  intro cap
  have lo : r j ≤ cap := le_min (hr j hj).2 (le_min f b)
  have hi : cap ≤ π/2 := min_le_left _ _
  have h := Real.cos_le_cos_of_nonneg_of_le_pi (hr j hj).1
    (show cap ≤ π by linarith [Real.pi_pos]) lo
  exact pow_le_pow_left₀ (Real.cos_nonneg_of_mem_Icc
      ⟨by linarith [(hr j hj).1, Real.pi_pos],hi⟩) h _

theorem hidden_flip (n : ℕ) (hn : 0 < n) :
    let d := π/(2*n)
    (cos (n*d))^2 = 0 ∧ (cos ((2*n)*d))^2 = 1 := by
  have hx : (n:ℝ) ≠ 0 := by positivity
  have a : (n:ℝ)*(π/(2*n)) = π/2 := by field_simp; ring
  have b : 2*(n:ℝ)*(π/(2*n)) = π := by field_simp
  dsimp
  rw [a,b,Real.cos_pi_div_two,Real.cos_pi]
  norm_num

end
#print axioms read
#print axioms even_ratio
#print axioms powers
#print axioms one_three
#print axioms endpoints
#print axioms unavoidable
#print axioms dyadic
#print axioms orbit
#print axioms bridge
#print axioms counter
#print axioms low_step
#print axioms lightcone
#print axioms erasure
#print axioms angle_step
#print axioms travel
#print axioms latch
#print axioms hidden_flip
end ReturnRing
