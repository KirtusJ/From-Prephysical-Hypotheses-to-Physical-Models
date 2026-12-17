import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Archimedean

import Mathlib.Tactic.FieldSimp

namespace FiniteDepth
noncomputable section

/-- Counts include both boundary axes, capped by total count. -/
structure Model (N : ℕ) (f : ℕ → ℕ → ℝ) : Prop where
  zero : f 0 0 = 0
  pos : ∀ i j, i+j ≤ N → 0 ≤ f i j
  avg : ∀ i j, i+j < N → f (i+1) j + f i (j+1) = 2 * (f i j + 1)

variable {N : ℕ} {f : ℕ → ℕ → ℝ}

theorem row_two (h : Model N f) (hN : 2 ≤ N) :
    f 2 0 + 2 * f 1 1 + f 0 2 = 8 := by
  linarith only [h.avg 0 0 (by omega), h.avg 1 0 (by omega),
      h.avg 0 1 (by omega), h.zero]

theorem bound_two (h : Model N f) (hN : 2 ≤ N) : f 1 1 ≤ 4 := by
  linarith only [row_two h hN, h.pos 2 0 (by omega), h.pos 0 2 (by omega)]

theorem row_three (h : Model N f) (hN : 3 ≤ N) :
    f 3 0 + 6 * f 1 1 + f 0 3 = 18 := by
  linarith only [row_two h (by omega), h.avg 2 0 (by omega),
    h.avg 1 1 (by omega), h.avg 0 2 (by omega)]

theorem bound_three (h : Model N f) (hN : 3 ≤ N) : f 1 1 ≤ 3 := by
  linarith only [row_three h hN, h.pos 3 0 (by omega), h.pos 0 3 (by omega)]

/-- A dual certificate on the full cone, without reflection assumptions. -/
theorem row_five (h : Model N f) (hN : 5 ≤ N) :
    40 * f 1 1 + 3 * (f 4 0 + f 0 4) + f 4 1 + f 1 4 = 114 := by
  linarith only [row_three h (by omega), h.avg 1 1 (by omega),
     h.avg 3 0 (by omega), h.avg 2 1 (by omega), h.avg 1 2 (by omega),
     h.avg 0 3 (by omega), h.avg 3 1 (by omega),
     h.avg 2 2 (by omega), h.avg 1 3 (by omega)]

theorem bound_five (h : Model N f) (hN : 5 ≤ N) :
    f 1 1 ≤ 57 / 20 := by
  linarith only [row_five h hN, h.pos 4 0 (by omega), h.pos 0 4 (by omega),
     h.pos 4 1 (by omega), h.pos 1 4 (by omega)]

/-- A finite-depth negative curvature even for a purely quadratic trial. -/
def trial (n : ℝ) (i j : ℕ) : ℝ :=
  (n * (i+j) - (i - (j:ℝ))^2) / (n-1)

theorem trial_model (n : ℝ) (hn : 1 < n) (hN : (N:ℝ) ≤ n) :
    Model N (trial n) := by
  constructor
  · simp [trial]
  · intro i j hij
    have hu : (i : ℝ) + (j:ℝ) ≤ n := by
      simpa using (Nat.cast_le.mpr hij : ((i+j:ℕ):ℝ) ≤ (N:ℝ)).trans hN
    apply div_nonneg _ (by linarith)
    nlinarith [mul_nonneg (show (0:ℝ) ≤ i by positivity) (show (0:ℝ) ≤ j by positivity),
      mul_le_mul_of_nonneg_right hu (show 0 ≤ (i:ℝ) + (j:ℝ) by positivity)]
  · intro i j _
    simp only [trial, Nat.cast_add, Nat.cast_one]
    have hd := sub_ne_zero.mpr (ne_of_gt hn)
    field_simp
    ring

theorem trial_value (n : ℝ) (hn : 1 < n) :
    trial n 1 1 = 2 + 2/(n-1) := by
  simp only [trial,Nat.cast_one]
  have hd := sub_ne_zero.mpr (ne_of_gt hn)
  field_simp
  ring

theorem trial_curvature (n : ℝ) (hn : 1 < n) :
    trial n 2 0 - 2 * trial n 1 0 + trial n 0 0 = -2/(n-1) := by
  simp only [trial,Nat.cast_zero,Nat.cast_one,Nat.cast_ofNat]
  have hd := sub_ne_zero.mpr (ne_of_gt hn)
  field_simp
  ring

theorem excess (hN : 2 ≤ N) :
    ∃ g : ℕ → ℕ → ℝ, Model N g ∧ 2 < g 1 1 := by
  have hn : 1 < (N:ℝ) := by exact_mod_cast hN
  refine ⟨trial N, trial_model N hn le_rfl, ?_⟩
  rw [trial_value _ hn]
  exact lt_add_of_pos_right _ (div_pos (by norm_num) (sub_pos.mpr hn))

theorem restrict {M : ℕ} (h : Model M f) (le : N ≤ M) : Model N f :=
  ⟨h.zero, fun i j le' => h.pos i j (le'.trans le),
    fun i j lt' => h.avg i j (lt_of_lt_of_le lt' le)⟩

def lift (d : ℕ) (u : ℕ → ℕ → ℕ) (i j : ℕ) : ℝ := (u i j : ℝ) / d

theorem integral (d : ℕ) (hd : 0 < d) (u : ℕ → ℕ → ℕ)
    (hz : u 0 0 = 0)
    (h : ∀ i j : Fin N, i.val + j.val < N →
      u (i.val+1) j.val + u i.val (j.val+1) = 2 * (u i.val j.val + d)) :
    Model N (lift d u) := by
  constructor
  · simp [lift,hz]
  · intros i j _
    unfold lift
    positivity
  · intro i j hk
    have h0 := h ⟨i, by omega⟩ ⟨j, by omega⟩ hk
    have e : (u (i+1) j:ℝ) + u i (j+1) = 2 * ((u i j:ℝ) + d) := by
      exact_mod_cast h0
    have hn : (d:ℝ) ≠ 0 := by positivity
    simp only [lift]
    field_simp
    linarith only [e]

def Maximum (n : ℕ) (x : ℝ) : Prop :=
  (∀ g, Model n g → g 1 1 ≤ x) ∧
  (∃ g, Model n g ∧ g 1 1 = x)

def table2 : ℕ → ℕ → ℕ
  | 0, 1 => 1
  | 1, 0 => 1
  | 1, 1 => 4
  | _, _ => 0

theorem table2_valid : Model 2 (lift 1 table2) :=
  integral 1 (by decide) table2 (by rfl) (by decide +kernel)

theorem maximum_2 : Maximum 2 4 := by
  refine ⟨fun _ h => bound_two h (by decide),
    lift 1 table2, restrict table2_valid (by decide), ?_⟩
  norm_num [lift,table2]

def table4 : ℕ → ℕ → ℕ
  | 0, 1 => 1
  | 1, 0 => 1
  | 0, 2 => 1
  | 1, 1 => 3
  | 2, 0 => 1
  | 1, 2 => 4
  | 2, 1 => 4
  | 1, 3 => 2
  | 2, 2 => 8
  | 3, 1 => 2
  | _, _ => 0

theorem table4_valid : Model 4 (lift 1 table4) :=
  integral 1 (by decide) table4 (by rfl) (by decide +kernel)

theorem maximum_3 : Maximum 3 3 := by
  refine ⟨fun _ h => bound_three h (by decide),
    lift 1 table4, restrict table4_valid (by decide), ?_⟩
  norm_num [lift,table4]

theorem maximum_4 : Maximum 4 3 := by
  refine ⟨fun _ h => bound_three h (by decide),
    lift 1 table4, restrict table4_valid (by decide), ?_⟩
  norm_num [lift,table4]

def table6 : ℕ → ℕ → ℕ
  | 0, 1 => 20
  | 1, 0 => 20
  | 0, 2 => 23
  | 1, 1 => 57
  | 2, 0 => 23
  | 0, 3 => 9
  | 1, 2 => 77
  | 2, 1 => 77
  | 3, 0 => 9
  | 1, 3 => 58
  | 2, 2 => 136
  | 3, 1 => 58
  | 0, 5 => 40
  | 2, 3 => 156
  | 3, 2 => 156
  | 5, 0 => 40
  | 0, 6 => 80
  | 1, 5 => 40
  | 3, 3 => 352
  | 5, 1 => 40
  | 6, 0 => 80
  | _, _ => 0

theorem table6_valid : Model 6 (lift 20 table6) :=
  integral 20 (by decide) table6 (by rfl) (by decide +kernel)

theorem maximum_5 : Maximum 5 (57 / 20) := by
  refine ⟨fun _ h => bound_five h (by decide),
    lift 20 table6, restrict table6_valid (by decide), ?_⟩
  norm_num [lift,table6]

theorem maximum_6 : Maximum 6 (57 / 20) := by
  refine ⟨fun _ h => bound_five h (by decide),
    lift 20 table6, restrict table6_valid (by decide), ?_⟩
  norm_num [lift,table6]

end

#print axioms row_two
#print axioms bound_two
#print axioms row_three
#print axioms bound_three
#print axioms row_five
#print axioms bound_five
#print axioms trial_model
#print axioms trial_value
#print axioms trial_curvature
#print axioms excess
#print axioms restrict
#print axioms integral
#print axioms table2_valid
#print axioms maximum_2
#print axioms table4_valid
#print axioms maximum_3
#print axioms maximum_4
#print axioms table6_valid
#print axioms maximum_5
#print axioms maximum_6

end FiniteDepth
