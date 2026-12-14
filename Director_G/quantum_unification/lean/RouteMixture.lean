import MarkedSums
import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic.FieldSimp

namespace Tagged
open Filter Finset
noncomputable section
set_option maxHeartbeats 800000
variable {A Ω ι : Type} [AddCommMonoid A] [Fintype ι]

/-- Point of contact with the physical model. Each row has a finite family
    of simultaneous checks. The last two assumptions are raw product equalities
    tested at an ordinary and a doubled (marked plus unmarked) probe. -/
structure Bank (f : Filter Ω) (T S : A →+ A) (e : A)
    (u : ι → A) (p n x y : ι → ℝ) (d : ℝ) (h : ι → Ω → A → ℝ) : Prop where
  expr : ∀ i, Read T S e (u i) (n i) (x i) (y i)
  prob : ∑ i, p i = 1
  count : ∑ i, n i = d
  square : ∑ i, ((x i)^2 + (y i)^2) = d
  row : ∀ i, Tests f T S e (p i) (h i)
  joint : ∀ i j, ∀ᶠ o in f, h i o (u j) = h j o (u i)
  jointMarked : ∀ i j, ∀ᶠ o in f, h i o (u j + T (u j)) = h j o (u i + T (u i))

variable {f : Filter Ω} {T S : A →+ A} {e : A}
    {u : ι → A} {p n x y : ι → ℝ} {d : ℝ} {h : ι → Ω → A → ℝ}

def part (h : ι → Ω → A → ℝ) (e : A) (o : Ω) (i : ι) := interference (h i o) e
def share (h : ι → Ω → A → ℝ) (e : A) (p : ι → ℝ) (o : Ω) := ∑ i, (p i-part h e o i)

def Form (p n x y : ι → ℝ) (d a : ℝ) :=
    ∀ i, p i*d = a*n i + (1-a)*((x i)^2 + (y i)^2)

theorem many (T S : A →+ A) (e : A) (N : ℕ) :
    Read T S e (N • e) (N:ℝ) (N:ℝ) 0 := by
  induction N with
  | zero => simpa using (Read.blank (T:=T) (S:=S) (e:=e))
  | succ k ih =>
    simpa only [succ_nsmul,Nat.cast_succ,add_zero] using (Read.pool ih Read.atom)

omit [Fintype ι] in
theorem unique_share {a b : ℝ} (H : Form p n x y d a) (G : Form p n x y d b)
    (diff : ¬ ∀ i, n i = (x i)^2 + (y i)^2) : a=b := by
  push_neg at diff
  obtain ⟨i,t⟩ := diff
  have eq : (a-b)*(n i - ((x i)^2 + (y i)^2)) = 0 := by linarith [H i,G i]
  exact sub_eq_zero.mp ((mul_eq_zero.mp eq).resolve_right (sub_ne_zero.mpr t))

variable (B : Bank f T S e u p n x y d h)
include B
theorem total_part (o : Ω) : ∑ i, part h e o i = 1 - share h e p o := by
  unfold share
  rw [sum_sub_distrib,B.prob]
  ring

theorem match_slots (i j : ι) :
    ∀ᶠ o in f,
      (p i-part h e o i)*n j = (p j-part h e o j)*n i ∧
      part h e o i*((x j)^2+(y j)^2) = part h e o j*((x i)^2+(y i)^2) := by
  filter_upwards [B.joint i j,B.jointMarked i j,
    mixed_weight (B.row i) (B.expr j),mixed_weight (B.row j) (B.expr i),
    dark_weight (B.row i) (B.expr j),dark_weight (B.row j) (B.expr i)] with o H J U V W Z
  unfold part
  constructor <;> linarith

theorem form_eventually : ∀ᶠ o in f, Form p n x y d (share h e p o) := by
  unfold Form
  apply eventually_all.mpr
  intro i
  have F := eventually_all.mpr (match_slots B i)
  filter_upwards [F] with o H
  have C := sum_congr (s₁:=univ) rfl (fun j _ => (H j).1)
  have Q := sum_congr (s₁:=univ) rfl (fun j _ => (H j).2)
  rw [← mul_sum, ← sum_mul, B.count] at C
  rw [← mul_sum, ← sum_mul, B.square, total_part B] at Q
  change (p i - part h e o i) * d = share h e p o * n i at C
  linarith

theorem lower_share : ∀ᶠ o in f, 0 ≤ share h e p o := by
  have H := eventually_all.mpr (fun i => count_nonneg (B.row i))
  filter_upwards [H] with o ho
  exact sum_nonneg fun i _ => ho i

theorem quadratic_pos (N : ℕ) :
    ∀ᶠ o in f, 0 ≤ share h e p o * N + (1-share h e p o) * (N:ℝ)^2 := by
  have I : ∀ i, ∀ᶠ o in f,
      0 ≤ (p i-part h e o i)*N + part h e o i*(N:ℝ)^2 := by
    intro i
    filter_upwards [(B.row i).nonneg (N • e),mixed_weight (B.row i) (many T S e N)]
      with o hp hw
    rw [hw] at hp
    simpa only [zero_pow (by decide : 2 ≠ 0),add_zero,part] using hp
  filter_upwards [eventually_all.mpr I] with o ho
  have H := sum_nonneg (s:=univ) fun i _ => ho i
  rw [sum_add_distrib, ← sum_mul, ← sum_mul, total_part B] at H
  exact H

/-- No assumption that h o stabilizes as the finite bank grows. -/
theorem count_or_wave [f.NeBot] :
    ∃ a : ℝ, 0 ≤ a ∧ a ≤ 1 ∧ Form p n x y d a := by
  obtain ⟨o,H,L⟩ := ((form_eventually B).and (lower_share B)).exists
  by_cases equal : ∀ i, n i = (x i)^2+(y i)^2
  · refine ⟨0,le_rfl,zero_le_one,?_⟩
    intro i
    rw [H i,equal i]
    ring
  let a := share h e p o
  refine ⟨a,L,?_,H⟩
  by_contra! ex
  have pos : 0 < a-1 := by linarith
  obtain ⟨N,hN⟩ := exists_nat_gt (a/(a-1))
  have U := (div_lt_iff₀ pos).mp hN
  have Npos : (0:ℝ) < N := lt_trans (div_pos (by linarith) pos) hN
  obtain ⟨b,G,Q⟩ := ((form_eventually B).and (quadratic_pos B N)).exists
  have eq : share h e p b = a := unique_share G H equal
  rw [eq] at Q
  linarith only [mul_lt_mul_of_pos_right U Npos,Q]

/- For the circuit with an appended double read, let n,q be the two original
    normalized columns. In the marked exit of the new bit, their contributions
    are n/2 and zero. In the bright exit they are n/2 and q. -/
omit B in
theorem read_marker {c q dark bright : ι → ℝ} {a : ℝ}
    (norm : ∑ i, c i = 1)
    (hd : ∀ i, dark i = a * (c i / 2))
    (hb : ∀ i, bright i = a * (c i / 2) + (1-a)*q i)
    (marginal : ∀ i, p i = bright i + dark i) :
    a = 2 * ∑ i, dark i ∧
    ∀ i, p i = (2 * ∑ j, dark j) * c i + (1-2 * ∑ j, dark j)*q i := by
  have eq : (∑ i, dark i) = a/2 := by
    simp_rw [hd,div_eq_mul_inv]
    rw [← mul_sum,← sum_mul,norm]
    ring
  rw [eq]
  constructor
  · ring
  · intro i
    rw [marginal, hb, hd]
    ring

omit B in
theorem no_correlated_copies {d : ℝ} (hh : d/2 = d^2) : d=0 ∨ d=1/2 := by
  have h : d*(d-1/2) = 0 := by linarith
  exact (mul_eq_zero.mp h).imp_right sub_eq_zero.mp

#print axioms read_marker
#print axioms no_correlated_copies
#print axioms match_slots
#print axioms form_eventually
#print axioms count_or_wave
end
end Tagged
