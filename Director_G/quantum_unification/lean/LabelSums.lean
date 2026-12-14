import GaussMove

/- Comparisons are on marked labels, with all other slots exact spectators.
   No positivity, continuity or statistical independence is needed below. -/
namespace Routes
open Finset
noncomputable section
set_option maxHeartbeats 500000
variable {ι : Type} [Fintype ι] [DecidableEq ι]
abbrev Row (ι : Type) := ι → G
def level (k : ℕ) (x : Row ι) : Prop := ∑ i, wt (x i) = 2 ^ k

def rest (i j : ι) := (univ.erase i).erase j

theorem splitSum {M : Type} [AddCommMonoid M] (f : ι → M) {i j : ι}
    (d : i ≠ j) : ∑ l, f l = ∑ l ∈ rest i j, f l + (f i + f j) := by
  have hj : j ∈ (univ.erase i : Finset ι) := mem_erase.mpr ⟨d.symm,mem_univ _⟩
  have H := sum_erase_add _ f hj
  have H' := sum_erase_add _ f (mem_univ i)
  unfold rest
  rw [← H', ← H]
  ac_rfl

theorem sumIff {M : Type} [AddCancelCommMonoid M] {f g : ι → M} {i j : ι}
    (d : i ≠ j) (h : ∀ l, l ≠ i → l ≠ j → f l = g l) :
    (∑ l, f l = ∑ l, g l) ↔ f i + f j = g i + g j := by
  have hr : ∑ l ∈ rest i j, f l = ∑ l ∈ rest i j, g l := by
    apply sum_congr rfl
    intro l hl
    simp only [rest, mem_erase, mem_univ, and_true] at hl
    exact h l hl.2 hl.1
  rw [splitSum f d, splitSum g d, hr]
  exact add_right_inj _

def edit (x : Row ι) (i j : ι) (u v : G) : Row ι :=
  fun l => if l=i then u else if l=j then v else x l

omit [Fintype ι] in
@[simp] theorem edit_i (x : Row ι) (i j : ι) (u v : G) : edit x i j u v i = u :=
  by simp [edit]
omit [Fintype ι] in
@[simp] theorem edit_j (x : Row ι) {i j : ι} (d : i ≠ j) (u v : G) :
    edit x i j u v j = v := by simp [edit,d.symm]
omit [Fintype ι] in
theorem edit_l (x : Row ι) {i j l : ι} (di : l ≠ i) (dj : l ≠ j) (u v : G) :
    edit x i j u v l = x l := by simp [edit,di,dj]

theorem edit_level {k : ℕ} {x : Row ι} (h : level k x) {i j : ι} (d : i ≠ j)
    {u v : G} (p : pair (x i) (x j) u v) : level k (edit x i j u v) := by
  unfold level at *
  rw [← h]
  apply (sumIff d (f:=fun l => wt (edit x i j u v l)) (g:=fun l => wt (x l))
    (fun l a b => congrArg wt (edit_l x a b u v))).mpr
  rw [edit_i,edit_j x d]
  exact pair_wt p

def slots (P : G → Prop) (x : Row ι) : Finset ι := by
  classical
  exact univ.filter fun i => P (x i)

omit [DecidableEq ι] in
@[simp] theorem slot {P : G → Prop} {x : Row ι} {i : ι} :
    i ∈ slots P x ↔ P (x i) := by
  classical
  simp [slots]

theorem decrease {P : G → Prop} {x : Row ι} {i j : ι} (d : i ≠ j)
    (a : P (x i)) {u v : G} (h : ¬ P u) (g : ¬ P v) :
    (slots P (edit x i j u v)).card < (slots P x).card := by
  apply card_lt_card
  refine ⟨?_,?_⟩
  · intro l hl
    rw [slot] at *
    by_cases li : l=i
    · subst l; rw [edit_i] at hl; contradiction
    by_cases lj : l=j
    · subst l; rw [edit_j x d] at hl; contradiction
    rwa [edit_l x li lj] at hl
  · intro bad
    have F := bad (slot.mpr a)
    rw [slot,edit_i] at F
    contradiction

omit [DecidableEq ι] in
theorem down_level {x : Row ι} {k : ℕ} (h : level (k+1) x)
    (f : ∀ l, ¬oddG (x l)) : ∃ z, level k z ∧ x = fun l => lift (z l) := by
  let z : Row ι := fun i => divG (x i)
  have e : x = fun l => lift (z l) := funext fun l => (descend (f l)).symm
  refine ⟨z,?_,e⟩
  rw [e] at h
  unfold level at *
  simp only [lift_wt,← mul_sum, pow_succ] at h
  linarith

theorem secondOdd {x : Row ι} {k : ℕ} (h : level (k+1) x) {i : ι} (a : oddG (x i)) :
    ∃ j, i ≠ j ∧ oddG (x j) := by
  by_contra! f
  have E : 2 ∣ ∑ l ∈ univ.erase i, wt (x l) := by
    apply dvd_sum
    intro l hl
    have he := (notOdd _).mp (f l (mem_erase.mp hl).1.symm)
    rcases he with he|he
    · have A := (parity _).2.1.mpr he; omega
    · have A := (parity _).2.2.mpr he; omega
  have A := (parity _).1.mpr a
  have F := sum_erase_add _ (fun l => wt (x l)) (mem_univ i)
  unfold level at h
  rw [h, pow_succ] at F
  obtain ⟨r,hr⟩ := E
  have e : wt (x i) = 2 * (2^k - r) := by linarith
  omega

theorem small_pair {x : Row ι} (h : level 1 x) {i j : ι} (d : i ≠ j)
    (a : oddG (x i)) (b : oddG (x j)) : wt (x i)=1 ∧ wt (x j)=1 := by
  unfold level at h
  rw [splitSum _ d, pow_one] at h
  have F : 0 ≤ ∑ l ∈ rest i j, wt (x l) := sum_nonneg fun l _ => wt_nonneg _
  have A := (parity _).1.mpr a
  have B := (parity _).1.mpr b
  have ai := wt_nonneg (x i)
  have bj := wt_nonneg (x j)
  omega

theorem oneSlot {x : Row ι} {k : ℕ} (h : level (k+2) x) {i j : ι} (d : i ≠ j)
    (a : oddG (x i)) (b : oddG (x j))
    (f : ∀ l, l ≠ i → l ≠ j → ¬ oddG (x l)) :
    ∃ l, l ≠ i ∧ l ≠ j ∧ onceG (x l) := by
  by_contra! bad
  have E : 4 ∣ ∑ l ∈ rest i j, wt (x l) := by
    apply dvd_sum
    intro l hl
    simp only [rest,mem_erase,mem_univ,and_true] at hl
    have e := ((notOdd _).mp (f l hl.2 hl.1)).resolve_left (bad l hl.2 hl.1)
    have A := (parity _).2.2.mpr e
    omega
  have A := (parity _).1.mpr a
  have B := (parity _).1.mpr b
  unfold level at h
  rw [splitSum _ d, pow_add, show (2:ℤ)^2 = 4 by norm_num] at h
  omega

theorem extra (size : 4 ≤ Fintype.card ι) (i j l : ι) : ∃ s, s ≠ i ∧ s ≠ j ∧ s ≠ l := by
  by_contra! f
  have h : univ ⊆ ({i,j,l} : Finset ι) := by
    intro s _
    simp only [mem_insert,mem_singleton]
    by_cases a : s=i
    · exact Or.inl a
    by_cases b : s=j
    · exact Or.inr (Or.inl b)
    exact Or.inr (Or.inr (f s a b))
  have e := card_le_card h
  have u := card_insert_le i ({j,l} : Finset ι)
  have v := card_insert_le j ({l} : Finset ι)
  rw [card_univ] at e
  rw [card_singleton] at v
  omega
end
end Routes
