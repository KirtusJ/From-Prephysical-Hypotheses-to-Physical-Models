import Mathlib.Algebra.Group.Pi.Basic
import Mathlib.GroupTheory.Commutator.Basic
import Mathlib.Algebra.BigOperators.Group.List.Defs
import Mathlib.Tactic.Group
import Mathlib.Algebra.Group.Action.Defs
import Mathlib.Algebra.Group.Subgroup.Basic

namespace RackWords
variable {G : Type} [Group G]

/-- In the quotient by the derived subgroup of the normal closure,
A is the abelian image of the normal closure. -/
structure Rect (A : Subgroup G) (w : Bool → Bool → G) : Prop where
  dx : w true false * (w false false)⁻¹ ∈ A
  dy : w false true * (w false false)⁻¹ ∈ A
  eq : w true true = w true false * (w false false)⁻¹ * w false true

variable (A : Subgroup G) [A.Normal]
variable (abel : ∀ x ∈ A, ∀ y ∈ A, x*y = y*x)
variable {a b : Bool → Bool → G}

theorem extend (x y u v : G) (h : x*y⁻¹ ∈ A) (k : u*v⁻¹ ∈ A) :
    (x*u)*(y*v)⁻¹ ∈ A := by
  have e : (x*u)*(y*v)⁻¹ = x*(u*v⁻¹)*x⁻¹*(x*y⁻¹) := by group
  rw [e]
  exact A.mul_mem (Subgroup.Normal.conj_mem (inferInstance : A.Normal) _ k x) h

include abel in
theorem concatenate (ha : Rect A a) (hb : Rect A b) :
    Rect A (fun i j => a i j * b i j) := by
  refine ⟨extend A _ _ _ _ ha.dx hb.dx, extend A _ _ _ _ ha.dy hb.dy, ?_⟩
  dsimp
  have y : (a false false)⁻¹ * a false true ∈ A := by
    have h := Subgroup.Normal.conj_mem (inferInstance : A.Normal) _ ha.dy (a false false)⁻¹
    convert h using 1
    group
  have c := abel _ y _ hb.dx
  rw [ha.eq,hb.eq]
  calc
    _ = a true false * (((a false false)⁻¹ * a false true) *
          (b true false * (b false false)⁻¹)) * b false true := by group
    _ = _ := by rw [c]; group

omit [A.Normal] in
theorem base (u : G) : Rect A (fun _ _ => u) := by
  constructor <;> simp [A.one_mem]

omit [A.Normal] in
theorem query (u v : G) (h : v*u⁻¹ ∈ A) :
    Rect A (fun x _ => if x then v else u) ∧
    Rect A (fun _ y => if y then v else u) := by
  constructor <;> constructor <;> simp [h, A.one_mem]

include abel in
theorem word (xs : List (Bool → Bool → G)) (letters : ∀ x ∈ xs, Rect A x) :
    Rect A (fun i j => (xs.map fun x => x i j).prod) := by
  induction xs with
  | nil => simpa using base A (1:G)
  | cons x xs ih =>
    have t : ∀ y ∈ xs, Rect A y := fun y h => letters y (by simp [h])
    have hx := letters x (by simp)
    simpa using concatenate A abel hx (ih t)

omit [A.Normal] in
theorem threeForceFour {Q : Type} [MulAction G Q] (h : Rect A a) (v : Q)
    (x : a true false • v = a false false • v)
    (y : a false true • v = a false false • v) :
    a true true • v = a false false • v := by
  rw [h.eq,mul_smul,y,mul_smul,inv_smul_smul,x]

section Synthesis
variable (W : Subgroup (Bool → Bool → G))

def whenBit (p : Bool → Bool → Bool) : G →* (Bool → Bool → G) where
  toFun g i j := if p i j then g else 1
  map_one' := by funext i j; simp
  map_mul' a b := by funext i j; simp; split <;> simp

variable (hc : ∀ g : G, (fun _ _ => g) ∈ W)

include hc in
theorem available {u v : G} (p : Bool → Bool → Bool)
    (h : (fun i j => if p i j then v else u) ∈ W) :
    Subgroup.normalClosure {v * u⁻¹} ≤ W.comap (whenBit p) := by
  let T := W.comap (whenBit p)
  have nv : T.Normal := by
    constructor
    intro t ht g
    change whenBit p t ∈ W at ht
    change whenBit p (g*t*g⁻¹) ∈ W
    have e : whenBit p (g*t*g⁻¹) =
        (fun _ _ => g) * whenBit p t * (fun _ _ => g⁻¹) := by
      funext i j
      simp [whenBit]
    rw [e]
    exact W.mul_mem (W.mul_mem (hc g) ht) (hc _)
  change Subgroup.normalClosure {v * u⁻¹} ≤ T
  apply Subgroup.normalClosure_le_normal
  rintro t (rfl : t = _)
  change whenBit p (v*u⁻¹) ∈ W
  have e : whenBit p (v*u⁻¹) =
      (fun i j => if p i j then v else u) * (fun _ _ => u⁻¹) := by
    funext i j
    simp [whenBit]
  rw [e]
  exact W.mul_mem h (hc _)

include hc in
theorem build {u v : G}
    (hx : (fun (i _ : Bool) => if i then v else u) ∈ W)
    (hy : (fun (_ j : Bool) => if j then v else u) ∈ W) :
    let N := Subgroup.normalClosure {v * u⁻¹}
    ⁅N, N⁆ ≤ W.comap (whenBit (fun i j => i && j)) := by
  intro N
  apply Subgroup.commutator_le.mpr
  intro g hg k hk
  have e : whenBit (fun i j => i && j) ⁅g, k⁆ =
      ⁅whenBit (fun i _ => i) g, whenBit (fun _ j => j) k⁆ := by
    funext i j
    cases i <;> cases j <;> simp [whenBit, commutatorElement_def]
  change whenBit _ ⁅g, k⁆ ∈ W
  rw [e, commutatorElement_def]
  have l := available W hc (fun i _ => i) hx hg
  have r := available W hc (fun _ j => j) hy hk
  exact W.mul_mem (W.mul_mem (W.mul_mem l r) (W.inv_mem l)) (W.inv_mem r)

theorem perfect {u v d : G} (step : v = d * u * d⁻¹)
    (hd : d ∈ ⁅Subgroup.normalClosure {v * u⁻¹}, Subgroup.normalClosure {v * u⁻¹}⁆) :
    let N := Subgroup.normalClosure {v * u⁻¹}
    N = ⁅N,N⁆ := by
  intro N
  let D := ⁅N,N⁆
  apply le_antisymm _ (Subgroup.commutator_le_right N N)
  apply Subgroup.normalClosure_le_normal
  intro z hz
  change z = v * u⁻¹ at hz
  rw [hz, step, mul_assoc d u, mul_assoc]
  exact D.mul_mem hd (Subgroup.Normal.conj_mem (inferInstance : D.Normal) _ (D.inv_mem hd) u)

#print axioms available
#print axioms build
#print axioms perfect
end Synthesis

#print axioms concatenate
#print axioms word
#print axioms threeForceFour
end RackWords
