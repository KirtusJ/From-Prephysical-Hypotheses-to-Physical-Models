import Mathlib.Analysis.NormedSpace.HahnBanach.Separation
import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.Topology.Order.Compact
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
open Finset

namespace EdgeProof
noncomputable section
set_option maxHeartbeats 1200000
variable {I E : Type} [Fintype I] [Fintype E]

def sign (x : ℝ) : ℝ := if x > 0 then 1 else if x < 0 then -1 else 0
def ternary (y : I → ℝ) := ∀ i, y i = 0 ∨ y i = 1 ∨ y i = -1
def active (y : I → ℝ) := univ.filter (fun i => y i ≠ 0)
def dot (x y : I → ℝ) := ∑ i, x i * y i
def cap (l r : E → I) (y : I → ℝ) := ∑ e, |y (l e) + y (r e)|

lemma layer (x y m : ℝ) (p : 0 < m) (hx : x = 0 ∨ m ≤ |x|)
    (hy : y = 0 ∨ m ≤ |y|) :
    |x+y| = m * |sign x + sign y| + |(x-m*sign x)+(y-m*sign y)| := by
  have split (u : ℝ) (hu : u = 0 ∨ m ≤ |u|) :
      (sign u = 0 ∧ u = 0) ∨ (sign u = 1 ∧ m ≤ u) ∨ (sign u = -1 ∧ u ≤ -m) := by
    rcases lt_trichotomy u 0 with h|h|h
    · right; right
      rw [abs_of_neg h] at hu
      exact ⟨by simp [sign,h,not_lt.mpr h.le], by rcases hu with h'|h' <;> linarith⟩
    · left; simp [h,sign]
    · right; left
      rw [abs_of_pos h] at hu
      exact ⟨by simp [sign,h],by rcases hu with h'|h' <;> linarith⟩
  rcases split x hx with ⟨a,b⟩|⟨a,b⟩|⟨a,b⟩ <;>
    rcases split y hy with ⟨c,d⟩|⟨c,d⟩|⟨c,d⟩ <;>
    rw [a,c] <;> norm_num
  all_goals
    simp only [abs_eq_max_neg,max_def]
    split_ifs <;> linarith

theorem ternary_suffices (l r : E → I) (z : I → ℝ) (a : ℝ)
    (test : ∀ y, ternary y → dot y z ≤ a * cap l r y) (y : I → ℝ) :
    dot y z ≤ a * cap l r y := by
  classical
  suffices ∀ n : ℕ, ∀ w : I → ℝ, (active w).card ≤ n → dot w z ≤ a * cap l r w from
    this _ y le_rfl
  intro n
  induction n using Nat.strong_induction_on with
  | h n ih =>
    intro w wn
    by_cases nz : (active w).Nonempty
    · obtain ⟨j,hj,hm⟩ := exists_min_image _ (fun i => |w i|) nz
      let m := |w j|
      have hj' : w j ≠ 0 := (mem_filter.mp hj).2
      have mp : 0 < m := abs_pos.mpr hj'
      have hh (i : I) : w i = 0 ∨ m ≤ |w i| := by
        by_cases h : w i = 0
        · exact Or.inl h
        · exact Or.inr (hm i (mem_filter.mpr ⟨mem_univ _,h⟩))
      let s := fun i => sign (w i)
      let u := fun i => w i - m * s i
      have smaller : active u ⊂ active w := by
        constructor
        · intro i hi
          simp only [active,mem_filter,mem_univ,true_and] at hi ⊢
          intro h
          exact hi (by simp [u,s,h,sign])
        · intro sub
          have ne := (mem_filter.mp (sub hj)).2
          apply ne
          dsimp [u,s,m]
          rcases lt_or_gt_of_ne hj' with h|h
          · simp [sign,not_lt.mpr h.le,h,abs_of_neg h]
          · simp [sign,h,abs_of_pos h]
      have prev := ih _ (lt_of_lt_of_le (card_lt_card smaller) wn) u le_rfl
      have st : ternary s := by
        intro i
        dsimp [s,sign]
        split
        · exact Or.inr (Or.inl rfl)
        · split
          · exact Or.inr (Or.inr rfl)
          · exact Or.inl rfl
      have dot_eq : dot w z = m * dot s z + dot u z := by
        unfold dot
        rw [mul_sum,← sum_add_distrib]
        apply sum_congr rfl
        intro i _
        dsimp [u]
        ring
      have cap_eq : cap l r w = m * cap l r s + cap l r u := by
        unfold cap
        rw [mul_sum,← sum_add_distrib]
        exact sum_congr rfl fun e _ => layer _ _ _ mp (hh (l e)) (hh (r e))
      rw [dot_eq,cap_eq]
      linarith [mul_le_mul_of_nonneg_left (test s st) mp.le]
    · apply test
      intro i
      left
      by_cases hi : w i = 0
      · exact hi
      · exact (nz ⟨i,mem_filter.mpr ⟨mem_univ _,hi⟩⟩).elim

def unit [DecidableEq I] (i : I) : I → ℝ := fun j => if i = j then 1 else 0

variable [DecidableEq I]
def edges (l r : E → I) : (E → ℝ) →ₗ[ℝ] (I → ℝ) where
  toFun u := ∑ e, u e • (unit (l e) + unit (r e))
  map_add' x y := by simp only [Pi.add_apply,add_smul,sum_add_distrib]
  map_smul' c x := by simp [mul_smul,smul_sum]

lemma evaluate (F : (I → ℝ) →L[ℝ] ℝ) (z : I → ℝ) :
    dot (fun i => F (unit i)) z = F z := by
  have rep : (∑ i, z i • unit i) = z := by
    funext j
    simp [sum_apply,unit]
  conv_rhs => rw [← rep,map_sum]
  simp [dot,map_smul,mul_comm]

theorem realizes (l r : E → I) (z : I → ℝ) (a : ℝ) (ha : 0 ≤ a)
    (test : ∀ y, ternary y → dot y z ≤ a * cap l r y) :
    ∃ u : E → ℝ, (∀ e, |u e| ≤ a) ∧ edges l r u = z := by
  let B : Set (E → ℝ) := Set.Icc (fun _ => -a) (fun _ => a)
  have c : Convex ℝ ((edges l r) '' B) := (convex_Icc _ _).linear_image _
  have k : IsCompact B := isCompact_Icc
  have closed := (k.image (edges l r).continuous_of_finiteDimensional).isClosed
  suffices hz : z ∈ edges l r '' B by
    obtain ⟨u,hu,rfl⟩ := hz
    exact ⟨u, fun e => abs_le.mpr ⟨hu.1 e,hu.2 e⟩,rfl⟩
  by_contra bad
  obtain ⟨F,t,lt,gt⟩ := geometric_hahn_banach_closed_point c closed bad
  let y := fun i => F (unit i)
  let b := fun e => y (l e) + y (r e)
  let u := fun e => if 0 ≤ b e then a else -a
  have mu : u ∈ B := by
    constructor <;> intro i <;> dsimp [u] <;> split <;> linarith
  have eq : F (edges l r u) = a * cap l r y := by
    change F (∑ e, u e • (unit (l e) + unit (r e))) = _
    unfold cap
    rw [map_sum,mul_sum]
    apply sum_congr rfl
    intro e _
    rw [map_smul,map_add,smul_eq_mul]
    change u e * b e = a * |b e|
    dsimp [u]
    split
    · next h => rw [abs_of_nonneg h]
    · next h => rw [abs_of_neg (lt_of_not_ge h)]; ring
  have bound := ternary_suffices l r z a test y
  rw [show dot y z = F z from evaluate F z,← eq] at bound
  exact (not_lt_of_ge bound) (lt_trans (lt _ ⟨u,mu,rfl⟩) gt)

theorem robust (l r : E → I) (z δ : I → ℝ) (a η : ℝ) (ha : 0 ≤ a)
    (test : ∀ y, ternary y → dot y z + η * ∑ i, |y i| ≤ a * cap l r y)
    (err : ∀ i, |δ i| ≤ η) :
    ∃ u : E → ℝ, (∀ e, |u e| ≤ a) ∧ edges l r u = z + δ := by
  apply realizes l r _ a ha
  intro y ty
  refine le_trans ?_ (test y ty)
  unfold dot
  rw [mul_sum,← sum_add_distrib]
  apply sum_le_sum
  intro i _
  rw [Pi.add_apply,mul_add]
  exact add_le_add le_rfl ((le_abs_self _).trans (by
    rw [abs_mul,mul_comm]; exact mul_le_mul_of_nonneg_right (err i) (abs_nonneg _)))
#print axioms layer
#print axioms ternary_suffices
#print axioms realizes
#print axioms robust
end
end EdgeProof
