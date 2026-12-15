import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Logic.Equiv.Basic

/- Algebraic part of packing infinitely many pairs. The spatial
estimates supply analysis, synthesis and their continuity on smooth
functions. The triple permutation here acts on unrestricted sequences. -/
namespace ShellSplit

variable {E A : Type*} [AddCommGroup E] [AddCommGroup A]
variable (read : E →+ A) (write : A →+ E) (dual : ∀ a, read (write a) = a)

include dual in
theorem complement (x : E) : read (x - write (read x)) = 0 := by
  rw [map_sub,dual,sub_self]

def split (dual : ∀ a, read (write a) = a) :
    E ≃ {x : E // read x = 0} × A where
  toFun x := (⟨x - write (read x), complement read write dual x⟩,read x)
  invFun y := y.1.val + write y.2
  left_inv x := by simp
  right_inv y := by
    rcases y with ⟨⟨x,hx⟩,a⟩
    simp [hx,dual]

variable {D : Type*}

def join (u : (ℕ → D) × (ℕ → D) × (ℕ → D)) (n : ℕ) : D :=
  if n % 3 = 0 then u.1 (n / 3) else
  if n % 3 = 1 then u.2.1 (n / 3) else u.2.2 (n / 3)

def take3 (v : ℕ → D) : (ℕ → D) × (ℕ → D) × (ℕ → D) :=
  (fun j => v (3*j), fun j => v (3*j+1), fun j => v (3*j+2))

theorem everyIndex (v : ℕ → D) : join (take3 v) = v := by
  funext n
  unfold join
  split_ifs
  all_goals
    dsimp [take3]
    congr 1
    omega

theorem everySource (v : (ℕ → D) × (ℕ → D) × (ℕ → D)) :
    take3 (join v) = v := by
  apply Prod.ext
  · funext j
    simp only [take3,join,show (3*j)%3=0 by omega, if_true, show (3*j)/3=j by omega]
  apply Prod.ext
  · funext j
    simp [take3,join,show (3*j+1)%3=1 by omega,show (3*j+1)/3=j by omega]
  funext j
  simp [take3,join,show (3*j+2)%3=2 by omega,show (3*j+2)/3=j by omega]

theorem exactPermutation : Function.Bijective (join (D:=D)) :=
  ⟨Function.LeftInverse.injective everySource,
   Function.RightInverse.surjective everyIndex⟩

/-- Given any triple reindexing bijective on the chosen coefficient
space, the extra coordinates are neither discarded nor duplicated. -/
def pack (dual : ∀ a, read (write a) = a) (σ : A × A × A ≃ A) :
    (E × A × A) ≃ E where
  toFun y :=
    let z := split read write dual y.1
    (split read write dual).symm (z.1, σ (z.2, y.2))
  invFun x :=
    let z := split read write dual x
    let u := σ.symm z.2
    ((split read write dual).symm (z.1,u.1), u.2)
  left_inv y := by simp
  right_inv y := by simp

theorem noLoss (dual : ∀ a, read (write a) = a) (σ : A × A × A ≃ A) :
    Function.Bijective (pack read write dual σ) := (pack read write dual σ).bijective

#print axioms complement
#print axioms everyIndex
#print axioms everySource
#print axioms exactPermutation
#print axioms noLoss
end ShellSplit
