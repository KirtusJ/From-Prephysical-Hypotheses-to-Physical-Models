import ConeBound

/- The reference norm has diagonal weight c_i. The unitary change of
   variables into ordinary l² multiplies the input at i by √c_i. -/
namespace ConeRayleigh
open ConeRows ConeTerms ConeBound Finset
noncomputable section

def energy (p a n : ℕ) (x : ℕ → ℝ) : ℝ :=
  ∑ i ∈ range n, c p a i * (x i)^2

def rad (p a i j : ℕ) : ℝ := c p a i * M p a i j

def quad (p a n : ℕ) (x : ℕ → ℝ) : ℝ :=
  ∑ i ∈ range n, ∑ j ∈ range n, rad p a i j * (x i * x j)

theorem symmetry (p a i j : ℕ) : rad p a i j = rad p a j i := by
  simp only [rad,M,show p+j+i=p+i+j by omega,div_eq_mul_inv]
  ring

theorem pair {u v : ℝ} (hu : 0 < u) (hv : 0 < v) (x y : ℝ) :
    2 * (x*y) ≤ (v*(x^2/u)) + (u*(y^2/v)) := by
  have hs := sq_nonneg (x*v-y*u)
  field_simp
  rw [le_div_iff₀ (mul_pos hu hv)]
  linarith only [hs]

theorem schur {p a : ℕ} (hp : 0 < p) (ha : 0 < a) (n : ℕ) (x w : ℕ → ℝ)
    (hw : ∀ i, 0 < w i) (k : ℝ)
    (rows : ∀ i, (∑ j ∈ range n, M p a i j * w j) ≤ k * w i) :
    quad p a n x ≤ k * energy p a n x := by
  let t := fun i j => rad p a i j * (w j * ((x i)^2 / w i))
  have h i j : 2 * (rad p a i j * (x i * x j)) ≤ t i j + t j i := by
    have hr : 0 ≤ rad p a i j := (mul_pos (cpos ha _) (mpos hp ha i j)).le
    unfold t
    rw [symmetry p a j i,← mul_add,mul_left_comm]
    exact mul_le_mul_of_nonneg_left (pair (hw i) (hw j) _ _) hr
  have sum : 2 * quad p a n x ≤ (∑ i ∈ range n, ∑ j ∈ range n, t i j) +
                ∑ j ∈ range n, ∑ i ∈ range n, t i j := by
    unfold quad
    rw [mul_sum,← sum_add_distrib]
    apply sum_le_sum
    intro i _
    rw [mul_sum,← sum_add_distrib]
    exact sum_le_sum fun j _ => h i j
  have a1 : (∑ i ∈ range n, ∑ j ∈ range n, t i j) ≤ k * energy p a n x := by
    unfold energy
    rw [mul_sum]
    apply sum_le_sum
    intro i _
    let u := c p a i * ((x i)^2 / w i)
    have hu : 0 ≤ u := mul_nonneg (cpos ha _).le (div_nonneg (sq_nonneg _) (hw i).le)
    calc
      _ = u * ∑ j ∈ range n, M p a i j * w j := by
        rw [mul_sum]
        apply sum_congr rfl
        intro j _
        unfold u t rad
        ring
      _ ≤ u * (k * w i) := mul_le_mul_of_nonneg_left (rows i) hu
      _ = k * (c p a i * x i ^ 2) := by
        have := hw i
        unfold u
        field_simp
        ring
  rw [sum_comm (s:=range n) (t:=range n) (f:=fun j i => t i j)] at sum
  linarith only [sum,a1]

def gap : ℝ := 1 - 1/(scale:ℝ)
theorem gap_lt : gap < 1 := sub_lt_self _ (one_div_pos.mpr (by exact_mod_cast spos))

theorem low {h a : ℕ} {w : List ℕ} (ok : passes h a w = true) (n : ℕ) (x : ℕ → ℝ) :
    quad (2*h) (a-2) n x ≤ gap * energy (2*h) (a-2) n x := by
  obtain ⟨hh,ha,_,_,_⟩ := accepted ok
  apply schur (by omega) (by omega) n x (W w) (fun i => (weights ok i).1)
  intro i
  have h₁ := pressure ok i n
  have hs : (0:ℝ) < scale := by exact_mod_cast spos
  have h₂ : 1/(scale:ℝ) * W w i ≤ 1 := by
    rw [div_mul_eq_mul_div,one_mul,div_le_iff₀ hs,one_mul]
    exact (weights ok i).2
  unfold gap
  linarith only [h₁,h₂]

theorem high {h a : ℕ} {w : List ℕ} (ok : passes h a w = true) :
    energy (2*h) (a+2) 18 (W w) < quad (2*h) (a+2) 18 (W w) := by
  obtain ⟨_,_,_,hl,rows⟩ := accepted ok
  unfold energy quad
  rw [← hl]
  apply sum_lt_sum_of_nonempty (by exact ⟨0,mem_range.mpr (by omega)⟩)
  intro i hi
  obtain ⟨hu,_,_,gt⟩ := rows i (mem_range.mp hi)
  calc
    _ = c (2*h) (a+2) i * W w i * W w i := by ring
    _ < c (2*h) (a+2) i * W w i * ∑ j ∈ range w.length, M (2*h) (a+2) i j * W w j :=
      mul_lt_mul_of_pos_left gt (mul_pos (cpos (by omega) i) hu)
    _ = _ := by
      rw [mul_sum]
      apply sum_congr rfl
      intro j _
      unfold rad
      ring

def enclosure (h a : ℕ) : Prop :=
  (∀ n x, quad (2*h) (a-2) n x ≤ gap * energy (2*h) (a-2) n x) ∧
  ∃ x, energy (2*h) (a+2) 18 x < quad (2*h) (a+2) 18 x

theorem bracket {h a : ℕ} {w : List ℕ} (ok : passes h a w = true) : enclosure h a :=
  ⟨low ok, W w, high ok⟩

theorem four : enclosure 1 601206389424 ∧ enclosure 2 957926492552 ∧
    enclosure 3 1307061777412 ∧ enclosure 4 1652200863565 :=
  ⟨bracket h1,bracket h2,bracket h3,bracket h4⟩

#print axioms pair
#print axioms schur
#print axioms gap_lt
#print axioms low
#print axioms high
#print axioms four
end
end ConeRayleigh
