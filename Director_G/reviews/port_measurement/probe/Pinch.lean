import Mathlib

/- Finite positive schedules, allowing repeated support points.
   The phase list is external. Each nontrivial phase supplies a nonnegative
   three-point factor, e.g. via the angle construction in the note. -/
namespace Pinch
noncomputable section
structure Plan where
  I : Type
  inst : Fintype I
  w : I → ℝ
  n : I → ℕ
  nonneg : ∀ i, 0 ≤ w i
  pos : ∀ i, 1 ≤ n i
  total : ∑ i, w i = 1

attribute [instance] Plan.inst

def eval (p : Plan) (z : ℂ) : ℂ := ∑ i, (p.w i : ℂ) * z^(p.n i)
def seed : Plan where
  I := Unit
  inst := inferInstance
  w := fun _ => 1
  n := fun _ => 1
  nonneg := by simp
  pos := by simp
  total := by simp

theorem one (p : Plan) : eval p 1 = 1 := by
  simpa [eval] using congrArg (fun x : ℝ => (x:ℂ)) p.total

def weights (b : ℝ) : Fin 3 → ℝ := ![1,b,1]
def extend (p : Plan) (m : ℕ) (b : ℝ) (hb : 0 ≤ b) : Plan where
  I := p.I × Fin 3
  inst := inferInstance
  w := fun i => p.w i.1 * (weights b i.2 / (2+b))
  n := fun i => p.n i.1 + i.2.val*m
  nonneg := by
    rintro ⟨i,j⟩
    apply mul_nonneg (p.nonneg i)
    apply div_nonneg _ (by positivity)
    fin_cases j <;> simp [weights,hb]
  pos := by
    intro i
    exact le_trans (p.pos i.1) (Nat.le_add_right _ _)
  total := by
    rw [Fintype.sum_prod_type, ← p.total]
    apply Finset.sum_congr rfl
    intro i _
    simp [Fin.sum_univ_succ,weights]
    field_simp
    ring

theorem step (p : Plan) (m : ℕ) (b : ℝ) (hb : 0 ≤ b) (z : ℂ) :
    eval (extend p m b hb) z = eval p z *
    ((1+(b:ℂ)*z^m+(z^m)^2)/(2+(b:ℂ))) := by
  have hn : 2+(b:ℂ) ≠ 0 := by exact_mod_cast (by positivity : (2:ℝ)+b ≠ 0)
  unfold eval
  dsimp [extend]
  rw [Fintype.sum_prod_type, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  simp [Fin.sum_univ_succ, weights, pow_add, two_mul]
  field_simp
  ring

def factorable (z : ℂ) : Prop :=
  ∃ (m : ℕ) (b : ℝ), 0 ≤ b ∧ 1+(b:ℂ)*z^m+(z^m)^2=0

theorem factor (z : ℂ) (m : ℕ) (b : ℝ) (hb : 0 ≤ b)
    (hz : z^m * star (z^m) = 1) (hr : z^m + star (z^m) = -(b:ℂ)) :
    factorable z := by
  refine ⟨m,b,hb,?_⟩
  linear_combination z^m * hr - hz

theorem plan (xs : List ℂ) (h : ∀ z ∈ xs, factorable z) :
    ∃ p : Plan, ∀ z ∈ xs, eval p z = 0 := by
  induction xs with
  | nil => exact ⟨seed, by simp⟩
  | cons a xs ih =>
    obtain ⟨m,b,hb,ha⟩ := h a (by simp)
    obtain ⟨p,hp⟩ := ih (by intro z hz; exact h z (by simp [hz]))
    refine ⟨extend p m b hb, ?_⟩
    intro z hz
    rw [step]
    rcases List.mem_cons.mp hz with he|ht
    · subst z; rw [ha,zero_div,mul_zero]
    · rw [hp z ht,zero_mul]

-- In an eigenbasis this applies simultaneously to every matrix entry.
theorem pinch (xs : List ℂ) (h : ∀ z ∈ xs, factorable z) :
    ∃ p : Plan, ∀ (z a : ℂ), z = 1 ∨ z ∈ xs ∨ a = 0 →
      eval p z * a = if z = 1 then a else 0 := by
  obtain ⟨p,hp⟩ := plan xs h
  refine ⟨p,?_⟩
  intro z a hv
  by_cases he : z=1
  · rw [if_pos he,he,one,one_mul]
  rw [if_neg he]
  rcases hv with h1|h2|h3
  · contradiction
  · rw [hp z h2,zero_mul]
  · rw [h3,mul_zero]

-- Five equally weighted taps in the 40-period example.
theorem fifth (z : ℂ) (h : z^40 = 1) (hn : z^8 ≠ 1) :
    z^1+z^9+z^17+z^25+z^33=0 := by
  apply (mul_eq_zero.mp (show (z^8-1)*(z^1+z^9+z^17+z^25+z^33)=0 from by
    linear_combination z*h)).resolve_left (sub_ne_zero.mpr hn)

theorem collision (a b : ℕ) (ha : a < 40) (hb : b < 40)
    (h : (26*a)%40=(26*b)%40) : a=b ∨ a+20=b ∨ b+20=a := by omega

-- A three-weight factor with nominal cosine c, evaluated off its design point.
theorem shifted (z : ℂ) (c r : ℝ) (hc : c < 1)
    (hz : z * star z = 1) (hr : z + star z = 2 * (r : ℂ)) :
    (1 - 2*(c:ℂ)*z + z^2)/(2-2*(c:ℂ)) = z * ((r-c : ℝ)/(1-c):ℝ) := by
  have h : (1:ℂ)-(c:ℂ) ≠ 0 := by exact_mod_cast (by linarith : (1:ℝ)-c ≠ 0)
  have h2 : (2:ℂ)-2*(c:ℂ) ≠ 0 := by exact_mod_cast (by linarith : (2:ℝ)-2*c ≠ 0)
  push_cast
  have hid : 1 - 2*(c:ℂ)*z + z^2 = 2*z*((r:ℂ)-c) := by
    linear_combination z*hr - hz
  rw [hid]
  field_simp
  ring

theorem cubic (z : ℂ) (c r b : ℝ) (hc : c < 1)
    (hz : ‖z‖ = 1) (hd : |r-c| ≤ b) :
    ‖(z * ((r-c : ℝ)/(1-c):ℝ))^3‖ ≤ (b/(1-c))^3 := by
  rw [norm_pow,norm_mul,hz,one_mul,Complex.norm_real,Real.norm_eq_abs,abs_div,
    abs_of_pos (by linarith : 0 < 1-c)]
  exact pow_le_pow_left₀ (by exact div_nonneg (abs_nonneg _) (by linarith))
    (div_le_div_of_nonneg_right hd (by linarith)) _

#print axioms shifted
#print axioms cubic
#print axioms fifth
#print axioms collision
#print axioms step
#print axioms factor
#print axioms pinch
end
end Pinch
