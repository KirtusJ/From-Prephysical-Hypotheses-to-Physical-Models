import Mathlib.Analysis.InnerProductSpace.Spectrum
import Mathlib.Tactic.Module

/- The dimension reduction in Q4. A negative orthogonally additive
   functional on two simultaneous polar structures has a negative block
   of real dimension at most four. The trace argument identifying that
   functional with a covariance test is in the manuscript. -/
namespace CommonPlanes
open Module
open scoped RealInnerProductSpace
set_option maxHeartbeats 700000
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable {J K : E →ₗ[ℝ] E}

def polar (J : E →ₗ[ℝ] E) : Prop :=
    (∀ x, J (J x) = -x) ∧ (∀ x y, ⟪J x,y⟫ = -⟪x,J y⟫)
def stable (J K : E →ₗ[ℝ] E) (U : Submodule ℝ E) : Prop :=
    (∀ x ∈ U, J x ∈ U) ∧ (∀ x ∈ U, K x ∈ U)

theorem symm (j : polar J) (k : polar K) :
    (J.comp K + K.comp J).IsSymmetric := by
  intro u v
  change ⟪J (K u) + K (J u),v⟫ = ⟪u,J (K v) + K (J v)⟫
  rw [inner_add_left, inner_add_right, j.2, k.2 u, k.2 (J u), j.2 u,
    neg_neg, neg_neg, add_comm]

theorem orth {U : Submodule ℝ E} (j : polar J)
    (h : ∀ x ∈ U, J x ∈ U) : ∀ x ∈ Uᗮ, J x ∈ Uᗮ := by
  intro x hx
  rw [Submodule.mem_orthogonal']
  intro y hy
  rw [j.2, (U.mem_orthogonal' x).mp hx (J y) (h y hy), neg_zero]

variable [FiniteDimensional ℝ E]

theorem restrict_eigen {W : Submodule ℝ E} (j : polar J) (k : polar K)
    (w : stable J K W) (nz : W ≠ ⊥) :
    ∃ eig : ℝ, ∃ x ∈ W, x ≠ 0 ∧ J (K x) + K (J x) = eig • x := by
  let T := J.comp K + K.comp J
  have preserve : ∀ x ∈ W, T x ∈ W :=
    fun x hx => W.add_mem (w.1 _ (w.2 _ hx)) (w.2 _ (w.1 _ hx))
  let S : W →ₗ[ℝ] W := T.restrict preserve
  have hs : S.IsSymmetric := fun x y => symm j k x.val y.val
  have pos : 0 < finrank ℝ W :=
    Module.finrank_pos_iff.mpr (Submodule.nontrivial_iff_ne_bot.mpr nz)
  have ev := hs.hasEigenvector_eigenvectorBasis rfl ⟨0,pos⟩
  let v := hs.eigenvectorBasis rfl ⟨0,pos⟩
  refine ⟨hs.eigenvalues rfl ⟨0,pos⟩, v.val, v.property, ?_, ?_⟩
  · intro h
    exact (Module.End.hasEigenvector_iff.mp ev).2 (Subtype.ext h)
  · exact congrArg Subtype.val ev.apply_eq_smul

theorem small {W : Submodule ℝ E} (j : polar J) (k : polar K)
    (w : stable J K W) (nz : W ≠ ⊥) :
    ∃ U : Submodule ℝ E, U ≤ W ∧ U ≠ ⊥ ∧ stable J K U ∧ finrank ℝ U ≤ 4 := by
  classical
  obtain ⟨r,x,hx,ne,e⟩ := restrict_eigen j k w nz
  let B : Finset E := {x,J x,K x,J (K x)}
  let U := Submodule.span ℝ (B : Set E)
  have bx : x ∈ U := Submodule.subset_span (by simp [B] : x ∈ (B : Set E))
  have bj : J x ∈ U := Submodule.subset_span (by simp [B] : J x ∈ (B : Set E))
  have bk : K x ∈ U := Submodule.subset_span (by simp [B] : K x ∈ (B : Set E))
  have bjk : J (K x) ∈ U :=
    Submodule.subset_span (by simp [B] : J (K x) ∈ (B : Set E))
  have f : K (J x) = r • x - J (K x) := by rw [← e, add_sub_cancel_left]
  have g : K (J (K x)) = r • K x + J x := by
    have h := congrArg K e
    rw [map_add,k.1,map_smul] at h
    exact sub_eq_iff_eq_add.mp (by simpa [sub_eq_add_neg] using h)
  refine ⟨U,?_,?_,?_,?_⟩
  · apply Submodule.span_le.mpr
    intro z hz
    simp only [B,Finset.mem_coe,Finset.mem_insert,Finset.mem_singleton] at hz
    rcases hz with rfl | rfl | rfl | rfl
    · exact hx
    · exact w.1 _ hx
    · exact w.2 _ hx
    · exact w.1 _ (w.2 _ hx)
  · intro eq
    rw [eq] at bx
    exact ne bx
  · constructor
    · intro y hy
      change y ∈ U.comap J
      refine (show U ≤ U.comap J from Submodule.span_le.mpr ?_) hy
      intro z hz
      change J z ∈ U
      simp only [B,Finset.mem_coe,Finset.mem_insert,Finset.mem_singleton] at hz
      rcases hz with rfl | rfl | rfl | rfl
      · exact bj
      · rw [j.1]; exact U.neg_mem bx
      · exact bjk
      · rw [j.1]; exact U.neg_mem bk
    · intro y hy
      change y ∈ U.comap K
      refine (show U ≤ U.comap K from Submodule.span_le.mpr ?_) hy
      intro z hz
      change K z ∈ U
      simp only [B,Finset.mem_coe,Finset.mem_insert,Finset.mem_singleton] at hz
      rcases hz with rfl | rfl | rfl | rfl
      · exact bk
      · rw [f]; exact U.sub_mem (U.smul_mem r bx) bjk
      · rw [k.1]; exact U.neg_mem bx
      · rw [g]; exact U.add_mem (U.smul_mem r bk) bj
  · refine (finrank_span_finset_le_card B).trans ?_
    have b1 := Finset.card_insert_le x ({J x,K x,J (K x)} : Finset E)
    have b2 := Finset.card_insert_le (J x) ({K x,J (K x)} : Finset E)
    have b3 := Finset.card_insert_le (K x) ({J (K x)} : Finset E)
    simp only [Finset.card_singleton] at b3
    unfold B
    omega

theorem negative_block (j : polar J) (k : polar K)
    (f : Submodule ℝ E → ℝ) (zero : f ⊥ = 0)
    (add : ∀ U V, stable J K U → stable J K V → V ≤ Uᗮ →
      f (U ⊔ V) = f U + f V)
    (neg : f ⊤ < 0) :
    ∃ U : Submodule ℝ E, stable J K U ∧ 0 < finrank ℝ U ∧
        finrank ℝ U ≤ 4 ∧ f U < 0 := by
  classical
  have existsNeg : ∃ n : ℕ, ∃ W : Submodule ℝ E, stable J K W ∧
      f W < 0 ∧ finrank ℝ W = n := by
    exact ⟨_,⊤,⟨fun _ _ => Submodule.mem_top,fun _ _ => Submodule.mem_top⟩,neg,rfl⟩
  obtain ⟨W,w,fw,dim⟩ := Nat.find_spec existsNeg
  have nz : W ≠ ⊥ := by rintro rfl; rw [zero] at fw; exact lt_irrefl _ fw
  obtain ⟨U,sub,nu,h,d⟩ := small j k w nz
  let V := Uᗮ ⊓ W
  have v : stable J K V :=
    ⟨fun x a => ⟨orth j h.1 x a.1,w.1 x a.2⟩,
     fun x a => ⟨orth k h.2 x a.1,w.2 x a.2⟩⟩
  have whole : U ⊔ V = W := by
    unfold V
    rw [← sup_inf_assoc_of_le _ sub, Submodule.sup_orthogonal_of_completeSpace, top_inf_eq]
  have lt : V < W := by
    refine ⟨inf_le_right,?_⟩
    intro back
    apply nu
    have incl : U ≤ Uᗮ := sub.trans (back.trans inf_le_left)
    apply bot_unique
    intro x hx
    exact inner_self_eq_zero.mp ((U.mem_orthogonal' x).mp (incl hx) x hx)
  have fv : 0 ≤ f V := by
    apply le_of_not_gt
    intro fneg
    have low : Nat.find existsNeg ≤ finrank ℝ V :=
      Nat.find_min' existsNeg ⟨V,v,fneg,rfl⟩
    rw [← dim] at low
    exact (not_lt_of_ge low) (Submodule.finrank_lt_finrank_of_lt lt)
  refine ⟨U,h,Module.finrank_pos_iff.mpr (Submodule.nontrivial_iff_ne_bot.mpr nu),d,?_⟩
  rw [← whole,add U V h v inf_le_left] at fw
  exact lt_of_le_of_lt (le_add_of_nonneg_right fv) fw

#print axioms negative_block
#print axioms symm
#print axioms orth
#print axioms restrict_eigen
#print axioms small
end CommonPlanes
