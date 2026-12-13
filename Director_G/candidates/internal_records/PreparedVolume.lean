import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.SplitIfs

open Finset
namespace PreparedVolume
variable {Q : Type} [DecidableEq Q]

/-- Each starting point needs a slot (time, displayed microstate).
Only injectivity for each fixed time on the support is required. -/
theorem packing (K D : Finset Q) (m : ℕ) (e : ℕ → Q → Q)
    (inj : ∀ i < m, Set.InjOn (e i) ↑K)
    (hit : ∀ s ∈ K, ∃ i < m, e i s ∈ D) :
    K.card ≤ m * D.card := by
  classical
  let t := fun s : Q => if h : s ∈ K then (hit s h).choose else 0
  have spec (s : Q) (h : s ∈ K) : t s < m ∧ e (t s) s ∈ D := by
    simp only [t,dif_pos h]
    exact (hit s h).choose_spec
  let f := fun s => (t s, e (t s) s)
  have one : Set.InjOn f ↑K := by
    intro s hs z hz eq
    have u : t s = t z := congrArg Prod.fst eq
    have v : e (t s) s = e (t z) z := congrArg Prod.snd eq
    apply inj (t s) (spec s hs).1 hs hz
    exact v.trans (by rw [u])
  have sub : K.image f ⊆ (range m) ×ˢ D := by
    intro u hu
    obtain ⟨s,hs,rfl⟩ := mem_image.mp hu
    exact mem_product.mpr ⟨mem_range.mpr (spec s hs).1,(spec s hs).2⟩
  simpa only [card_image_of_injOn one,card_product,card_range] using card_le_card sub

theorem twoAnswers (K F T U : Finset Q) (m : ℕ)
    (kf : Disjoint K F) (kt : Disjoint K T) (ft : Disjoint F T)
    (sub : K ∪ F ∪ T ⊆ U)
    (e₀ e₁ : ℕ → Q → Q)
    (i₀ : ∀ i < m, Set.InjOn (e₀ i) ↑K) (i₁ : ∀ i < m, Set.InjOn (e₁ i) ↑K)
    (h₀ : ∀ s ∈ K, ∃ i < m, e₀ i s ∈ F)
    (h₁ : ∀ s ∈ K, ∃ i < m, e₁ i s ∈ T) :
    (m+2)*K.card ≤ m*U.card := by
  have a := packing K F m e₀ i₀ h₀
  have b := packing K T m e₁ i₁ h₁
  have c := Nat.mul_le_mul_left m (card_le_card sub)
  rw [card_union_of_disjoint (disjoint_union_left.mpr ⟨kt,ft⟩),
    card_union_of_disjoint kf,Nat.mul_add,Nat.mul_add] at c
  rw [Nat.add_mul]
  omega

-- Direct binary source. Labels 0..m-1 are silent, m and m+1 display 0 and 1.
def advance (m d s : ℕ) :=
  if s+1 < m then s+1 else if s+1 = m then d else if s = d then 0 else s

def retreat (m d s : ℕ) :=
  if s = 0 then d else if s < m then s-1 else if s = d then m-1 else s

theorem cycle (m d s : ℕ) (hm : 0 < m) (hd : m ≤ d) (hu : d ≤ m+1)
    (hs : s ≤ m+1) :
    retreat m d (advance m d s) = s ∧ advance m d (retreat m d s) = s ∧
    advance m d s ≤ m+1 ∧ (s < m ∨ s = d → advance m d s < m ∨ advance m d s = d) := by
  refine ⟨?_,?_,?_,?_⟩ <;> simp only [retreat,advance] <;> split_ifs <;> first | contradiction | omega

def trace (m d s : ℕ) : ℕ → ℕ
  | 0 => s
  | t+1 => trace m d (advance m d s) t

theorem report (m d s t : ℕ) (h : s+t+1 = m) : trace m d s (t+1) = d := by
  induction t generalizing s with
  | zero => simp [trace,advance,show s+1 = m by omega]
  | succ t ih =>
    rw [trace,show advance m d s = s+1 from if_pos (by omega)]
    apply ih
    omega

#print axioms packing
#print axioms twoAnswers
#print axioms cycle
#print axioms report
end PreparedVolume
