import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Module.LinearMap.End

namespace FluxFilter

/- Bounded rational block filter. The algebraic proof assumes an inverse
of c I + D^2. Domain estimates for its existence are analytic. -/
variable {M : Type*} [AddCommGroup M] [Module ℝ M]

theorem on_eigenvector (P Q : M →ₗ[ℝ] M) (c s : ℝ) (x : M)
    (inv : ∀ y, Q (c • y + P y) = y) (eig : P x = s • x)
    (h : c+s ≠ 0) : Q x = (c+s)⁻¹ • x := by
  have hi := inv x
  rw [eig,← add_smul,map_smul] at hi
  calc
    Q x = (c+s)⁻¹ • ((c+s) • Q x) := (inv_smul_smul₀ h _).symm
    _ = _ := by rw [hi]

noncomputable def selectMode (P Q : M →ₗ[ℝ] M) (c : ℝ) (x : M) : M :=
  c • (Q x - P (Q x))

theorem filter_zero (P Q : M →ₗ[ℝ] M) (c : ℝ) (hc : 0 < c) (x : M)
    (inv : ∀ y, Q (c • y + P y) = y) (eig : P x = 0) :
    selectMode P Q c x = x := by
  have h := on_eigenvector P Q c 0 x inv (by simpa using eig) (by linarith)
  unfold selectMode
  rw [h, map_smul,eig,smul_zero,sub_zero,add_zero,smul_inv_smul₀ hc.ne']

theorem filter_one (P Q : M →ₗ[ℝ] M) (c : ℝ) (hc : 0 < c) (x : M)
    (inv : ∀ y, Q (c • y + P y) = y) (eig : P x = x) :
    selectMode P Q c x = 0 := by
  have h := on_eigenvector P Q c 1 x inv (by simpa using eig) (by linarith)
  unfold selectMode
  rw [h,map_smul,eig,sub_self,smul_zero]

theorem create (P Q B : M →ₗ[ℝ] M) (c : ℝ) (hc : 0 < c) (x v : M)
    (inv : ∀ y, Q (c • y + P y) = y) (eig : P x = x) (hb : B x = v) :
    (c+1) • B (Q x) = v := by
  have h := on_eigenvector P Q c 1 x inv (by simpa using eig) (by linarith)
  rw [h,map_smul,hb,smul_inv_smul₀ (by linarith : c+1 ≠ 0)]

theorem rotation_plane (X : M →ₗ[ℝ] M) (x v : M)
    (h0 : X x = v) (h1 : X v = -x) (a b : ℝ) :
    X (a • x + b • v) = a • v - b • x := by
  rw [map_add,map_smul,map_smul,h0,h1,smul_neg,sub_eq_add_neg]

theorem commutation (L J T : M →ₗ[ℝ] M) (h : ∀ x, L (J x) = J (L x) + T x)
    (x : M) :
    L (L (J x)) = J (L (L x)) + T (L x) + L (T x) := by
  rw [h,map_add,h]

#print axioms on_eigenvector
#print axioms filter_zero
#print axioms filter_one
#print axioms create
#print axioms rotation_plane
#print axioms commutation
end FluxFilter
