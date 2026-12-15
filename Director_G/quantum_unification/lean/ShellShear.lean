import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Tactic.Ring

/- U and V include the square root of two. The two auxiliary
phase spaces can be different. The scalar pairing identity below
implies invariance of its antisymmetrization, the symplectic form.
It assumes the indicated transpose maps exist on the test spaces. -/
namespace ShellShear
variable {X A C : Type*}
      [AddCommGroup X] [AddCommGroup A] [AddCommGroup C]

structure Space (E F G : Type*) where
  q : E
  p : E
  a : F
  b : F
  c : G
  d : G

variable (U : A → X) (Ut : X → A) (V : C → X) (Vt : X → C)

def push (x : Space X A C) : Space X A C :=
  ⟨x.q+U x.a, x.p+V x.d, x.a, x.b-Ut x.p, x.c-Vt (x.q+U x.a), x.d⟩

def pull (y : Space X A C) : Space X A C :=
  ⟨y.q-U y.a, y.p-V y.d, y.a, y.b+Ut (y.p-V y.d), y.c+Vt y.q, y.d⟩

theorem reverse (x : Space X A C) :
    pull U Ut V Vt (push U Ut V Vt x) = x := by
  simp [push,pull]

theorem onto (y : Space X A C) :
    push U Ut V Vt (pull U Ut V Vt y) = y := by
  simp [push,pull]

theorem bijective : Function.Bijective (push U Ut V Vt) :=
  ⟨Function.LeftInverse.injective (reverse U Ut V Vt),
   Function.RightInverse.surjective (onto U Ut V Vt)⟩

variable (K : X →+ X →+ ℝ) (L : A →+ A →+ ℝ) (N : C →+ C →+ ℝ)

noncomputable def pair (x y : Space X A C) : ℝ :=
  K x.q y.p + L x.a y.b + N x.c y.d

theorem preserves (h : ∀ a p, K (U a) p = L a (Ut p))
    (k : ∀ q d, K q (V d) = N (Vt q) d) (x y : Space X A C) :
    pair K L N (push U Ut V Vt x) (push U Ut V Vt y) = pair K L N x y := by
  unfold pair push
  dsimp
  rw [map_add (K _), k, map_add K, map_sub (L _), map_sub N]
  simp only [AddMonoidHom.add_apply, AddMonoidHom.sub_apply, h]
  ring

theorem symplectic (h : ∀ a p, K (U a) p = L a (Ut p))
    (k : ∀ q d, K q (V d) = N (Vt q) d) (x y : Space X A C) :
    pair K L N (push U Ut V Vt x) (push U Ut V Vt y) -
    pair K L N (push U Ut V Vt y) (push U Ut V Vt x) =
    pair K L N x y - pair K L N y x := by
  rw [preserves U Ut V Vt K L N h k, preserves U Ut V Vt K L N h k]

#print axioms reverse
#print axioms onto
#print axioms bijective
#print axioms preserves
#print axioms symplectic
end ShellShear
