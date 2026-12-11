import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.Linarith

/-!
Positive vertex-kernel tests. Each read is exhaustive and in a separate ensemble.
Fixed completion at five ticks: index 0 auxiliary, 1=(1,+), 2=(1,-), 3=(2,+),
4=(2,-), ..., 9=(5,+), 10=(6,+), 11=root, 13=T(00), 20=T(01), 29=T(100).
Indices 11..39 are the reachable tree words in lexicographic order. The two
settings reverse only the sign of column T(100). Extra completion columns are
pinned here. The computations use at most five steps.
-/
namespace PositiveArrival

abbrev V := Fin 40
abbrev Edge := Nat × Int
def table : Array (Edge × Edge) := #[
  ((6, 1), (9, -1)), ((3, 1), (11, 1)), ((3, 1), (11, -1)), ((5, 1), (2, 1)),
  ((5, 1), (2, -1)), ((7, 1), (4, 1)), ((7, 1), (4, -1)), ((9, 1), (6, 1)),
  ((8, 1), (10, -1)), ((10, 1), (8, 1)), ((12, 1), (27, -1)), ((12, 1), (27, 1)),
  ((13, 1), (20, 1)), ((14, 1), (17, 1)), ((15, 1), (16, 1)), ((14, 1), (17, -1)),
  ((15, 1), (16, -1)), ((18, 1), (19, 1)), ((18, 1), (19, -1)), ((21, 1), (24, -1)),
  ((21, 1), (24, 1)), ((22, 1), (23, 1)), ((22, 1), (23, -1)), ((25, 1), (26, -1)),
  ((25, 1), (26, 1)), ((28, 1), (33, -1)), ((29, 1), (30, -1)), ((28, 1), (33, 1)),
  ((29, 1), (30, 1)), ((13, 1), (20, -1)), ((31, 1), (32, 1)), ((31, 1), (32, -1)),
  ((34, 1), (37, -1)), ((34, 1), (37, 1)), ((35, 1), (36, 1)), ((35, 1), (36, -1)),
  ((38, 1), (39, -1)), ((38, 1), (39, 1)), ((0, 1), (1, 1)), ((0, 1), (1, -1))]

def column (rev : Bool) (x : Nat) : Edge × Edge :=
  let (a,b) := table[x]?.getD default
  if rev && x==29 then ((a.1,-a.2),(b.1,-b.2)) else (a,b)

def dot (rev : Bool) (i j : V) : Int :=
  let a := column rev i
  let b := column rev j
  (([a.1,a.2].flatMap fun x => [b.1,b.2].map fun y =>
    if x.1 == y.1 then x.2*y.2 else 0)).sum

set_option maxRecDepth 3000
set_option maxHeartbeats 4000000

theorem finiteCarrier : ∀ (r : Bool) (i j : V), dot r i j = if i==j then 2 else 0 := by decide

inductive View | coherent | departure | full deriving DecidableEq
abbrev Row := Nat × Nat × Int

def expand (rev : Bool) (view : View) (t : Nat) (row : Row) : List Row :=
  let (v,label,a) := row
  let (f,g) := column rev v
  [f,g].zipIdx |>.map fun ((w,b),k) =>
    let key := match view with
    | .coherent => 0
    | .departure => if v>0 && v≤10 && w==11 && label==0 then t else label
    | .full => 2*label+k
    (w,key,a*b)

def paths (rev : Bool) (view : View) (src : V) : Nat → List Row
  | 0 => [(src.val,0,1)]
  | t+1 => (paths rev view src t).flatMap (expand rev view (t+1))

/-- Integer mass numerator; probabilities have denominator 2^t. -/
def mass (rev : Bool) (view : View) (src : V) (t : Nat) (x : V) : Int :=
  let rs := (paths rev view src t).filter fun row => row.1 == x.val
  let labels := (rs.map fun row => row.2.1).eraseDups
  (labels.map fun key => (((rs.filter fun row => row.2.1==key).map fun row => row.2.2).sum)^2).sum

theorem preparationsAgree : ∀ (r : Bool) (x : V) (n : Fin 4),
    mass r .coherent 1 (n.val+1) x = mass r .coherent 2 (n.val+1) x := by decide

theorem splitPreparation : ∀ r : Bool,
    (mass r .coherent 1 5 13,mass r .coherent 1 5 20) = (if r then (4,0) else (0,4)) ∧
    (mass r .coherent 2 5 13,mass r .coherent 2 5 20) = (if r then (0,4) else (4,0)) ∧
    (∀ x : V, x≠13 → x≠20 → mass r .coherent 1 5 x = mass r .coherent 2 5 x) := by decide

theorem dephasedPreparations : ∀ (r : Bool) (x : V) (n : Fin 5),
    mass r .departure 1 (n.val+1) x = mass r .departure 2 (n.val+1) x ∧
    mass r .full 1 (n.val+1) x = mass r .full 2 (n.val+1) x := by decide

/-- The line cancellation survives the tree's first-arrival tag; resolving
    each complete path restores a nonzero dark-port probability. -/
theorem dominatedSources : ∀ (r : Bool) (view : View),
   (∀ x : V, mass r view 1 1 x ≤ mass r view 1 3 x) ∧
   mass r view 1 2 2=1 ∧ mass r view 1 4 2=(if view = .full then 2 else 0) := by
  intro r view
  cases r <;> cases view <;> decide

/-- Graph-free bridge for any common continuation depending only on the
    current vertex law; allows time-varying steps. -/
theorem commonContinuation {S T : Type*} (p q : S) (a b : T) (hpq : p=q) (hab : a≠b) :
    ¬ ∃ f : S → T, f p=a ∧ f q=b := by
  rintro ⟨f,h1,h2⟩
  exact hab (h1.symm.trans ((congrArg f hpq).trans h2))

noncomputable def prob (r : Bool) (view : View) (src : V) (t : Nat) (x : V) : ℝ :=
  (mass r view src t x : ℝ) / 2^t

/-- No common channel on vertex laws can evolve the equal one-tick laws
    into the two observed five-tick laws; applies separately to both signs. -/
theorem noCommonChannel (r : Bool) : ¬ ∃ f : (V → ℝ) → (V → ℝ),
    f (prob r .coherent 1 1) = prob r .coherent 1 5 ∧
    f (prob r .coherent 2 1) = prob r .coherent 2 5 := by
  apply commonContinuation
  · funext x
    unfold prob
    rw [show mass r .coherent 1 1 x = mass r .coherent 2 1 x from preparationsAgree r x 0]
  · intro eq
    have cut := congrFun eq 13
    unfold prob at cut
    obtain ⟨ha,hb,_⟩ := splitPreparation r
    have hA := congrArg Prod.fst ha
    have hB := congrArg Prod.fst hb
    cases r <;> simp at hA hB <;> norm_num [hA,hB] at cut

noncomputable def push {α β : Type*} [Fintype α] (K : α → β → ℝ)
    (p : α → ℝ) (y : β) : ℝ := ∑ x, p x * K x y

/-- Positivity alone preserves pointwise dominance; no row support or even
    normalization condition is required. -/
theorem positiveDominance {α β : Type*} [Fintype α] (K : α → β → ℝ)
    (pos : ∀ x y, 0≤K x y) (p q : α → ℝ) (c : ℝ) (dom : ∀ x, c*p x ≤ q x) (y : β) :
    c*push K p y ≤ push K q y := by
  unfold push
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro x _
  rw [←mul_assoc]
  exact mul_le_mul_of_nonneg_right (dom x) (pos x y)

/-- A single source rules out every homogeneous positive kernel. This
    separate test also excludes it for the first-arrival-tagged preparation. -/
theorem noOneSourceKernel (r : Bool) (view : View) (hview : view ≠ .full) :
    ¬ ∃ K : V → V → ℝ, (∀ x y, 0 ≤ K x y) ∧
      push K (prob r view 1 1)=prob r view 1 2 ∧
      push K (prob r view 1 3)=prob r view 1 4 := by
  rintro ⟨K,pos,k1,k3⟩
  obtain ⟨d,h2,h4⟩ := dominatedSources r view
  have dom (x : V) : (1/4:ℝ)*prob r view 1 1 x ≤ prob r view 1 3 x := by
    have raw : (mass r view 1 1 x : ℝ) ≤ (mass r view 1 3 x : ℝ) := by exact_mod_cast d x
    unfold prob
    norm_num
    linarith
  have bound := positiveDominance K pos _ _ (1/4) dom (2 : V)
  rw [k1,k3] at bound
  norm_num [prob,h2,h4,hview] at bound

/-- Unbounded moving-shift Hadamard walk. Position is a signed integer. -/
abbrev LinePath := Int × Bool × Int

def linePaths (start : Bool) : Nat → List LinePath
  | 0 => [(0,start,1)]
  | t+1 => (linePaths start t).flatMap fun ⟨x,inRight,a⟩ =>
      [(x+1,true,a),(x-1,false,if inRight then a else -a)]

def lineMass (s : Bool) (t : Nat) (x : Int) (rail : Bool) : Int :=
  let paths := (linePaths s t).filter fun row => row.1 == x && row.2.1 == rail
  (paths.map fun row => row.2.2).sum ^ 2

theorem linePanel (s : Bool) :
    let pos := [-3,-1,1,3]
    (pos.map fun x => lineMass s 3 x true) = (if s then [0,1,4,1] else [0,1,0,1]) ∧
    (pos.map fun x => lineMass s 3 x false) = (if s then [1,0,1,0] else [1,4,1,0]) := by
  cases s <;> decide

theorem equalLineOne (x : Int) (rail : Bool) :
    lineMass true 1 x rail = lineMass false 1 x rail := by
  cases rail <;> simp [lineMass,linePaths,List.filter]
  all_goals split
  all_goals simp_all
  all_goals subst x
  all_goals decide

/-- Positive-position and right-rail cuts each distinguish the two three-tick
    distributions by four units out of eight. -/
theorem lineCuts : ∀ s : Bool,
    (lineMass s 3 1 true + lineMass s 3 1 false + lineMass s 3 3 true + lineMass s 3 3 false,
     ([-3,-1,1,3].map fun x => lineMass s 3 x true).sum) = if s then (6,6) else (2,2) := by
  decide

/-- No vertex-law continuation recovers even the single rightward position cut
    from the common one-tick line law. Denominators are common at each clock. -/
theorem noLineContinuation : ¬ ∃ f : (Int → Bool → Int) → Int,
    f (lineMass true 1)=6 ∧ f (lineMass false 1)=2 := by
  apply commonContinuation
  · funext x rail
    exact equalLineOne x rail
  · decide

#print axioms finiteCarrier
#print axioms noCommonChannel
#print axioms noOneSourceKernel
#print axioms noLineContinuation
#print axioms lineCuts
end PositiveArrival
