/-! Five-step walk: core Lean 4.12.0 only. true = right = +1. -/

/-- all Bool lists of length n -/
def allLists : Nat → List (List Bool)
  | 0 => [[]]
  | n+1 => (allLists n).map (true :: ·) ++ (allLists n).map (false :: ·)

def allH : List (List Bool) := allLists 5

/-- sites x_0, x_1, ..., starting at x -/
def walk : Int → List Bool → List Int
  | x, [] => [x]
  | x, b :: t => x :: walk (x + if b then 1 else -1) t

/-- x_s -/
def site (h : List Bool) (s : Nat) : Int := (walk 0 h).getD s 0
/-- a_s for s ≥ 1 (a_s = h[s-1]) -/
def step (h : List Bool) (s : Nat) : Bool := h.getD (s - 1) true

/-- number of consecutive (left,left) pairs in a list -/
def llCount : List Bool → Nat
  | a :: b :: t => (if !a && !b then 1 else 0) + llCount (b :: t)
  | _ => 0

/-- sigma(h) = (-1)^#{s in 1..5 : a_{s-1} = left ∧ a_s = left}, a_0 = right -/
def sigma (h : List Bool) : Int := if llCount (true :: h) % 2 = 0 then 1 else -1

/-- visit vector: x_0..x_4 as a list (multiset up to List.Perm) -/
def visits (h : List Bool) : List Int := (walk 0 h).take 5

def endVertex (h : List Bool) : Int × Bool := (site h 5, step h 5)

def tag (h : List Bool) : Bool × Bool × Bool :=
  (!step h 1, !step h 2, !step h 3 && decide (site h 3 ≠ -1))

def key (h : List Bool) : (Int × Bool) × (Bool × Bool × Bool) := (endVertex h, tag h)

def isum (l : List Int) : Int := l.foldr (· + ·) 0

/-- unordered pairs (i < j) -/
def pairs {α} : List α → List (α × α)
  | [] => []
  | a :: t => t.map (a, ·) ++ pairs t

def samePairs : List (List Bool × List Bool) :=
  (pairs allH).filter (fun p => decide (key p.1 = key p.2))

/-! CONTROL -/
theorem control_count : allH.length = 32 ∧ allH.Nodup := by decide

theorem control_complete : ∀ h : List Bool, h.length = 5 → h ∈ allH := by
  intro h hl
  match h, hl with
  | [a, b, c, d, e], _ => cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> decide

/-! S1 -/
theorem S1 : (allH.map key).eraseDups.length = 28 := by decide

/-! S2 -/
theorem S2 : ∀ h h' : List Bool, h.length = 5 → h'.length = 5 → h ≠ h' → key h = key h' →
    (visits h ++ [-1]).Perm (visits h' ++ [1]) ∨ (visits h ++ [1]).Perm (visits h' ++ [-1]) := by
  intro h h' hl hl' hne hk
  have H : ∀ h ∈ allH, ∀ h' ∈ allH, h ≠ h' → key h = key h' →
      (visits h ++ [-1]).Perm (visits h' ++ [1]) ∨ (visits h ++ [1]).Perm (visits h' ++ [-1]) := by
    decide
  exact H h (control_complete h hl) h' (control_complete h' hl') hne hk

/-! S3 (summed over all classes ending at site x) -/
theorem samePairs_eq : samePairs =
    [([true, false, true, false, true], [true, false, false, true, true]),
     ([true, false, true, false, false], [true, false, false, true, false]),
     ([false, true, true, false, true], [false, true, false, true, true]),
     ([false, true, true, false, false], [false, true, false, true, false])] := by decide

theorem samePairs_complete : ∀ h h' : List Bool, h.length = 5 → h'.length = 5 → h ≠ h' →
    key h = key h' → (h, h') ∈ samePairs ∨ (h', h) ∈ samePairs := by
  intro h h' hl hl' hne hk
  have H : ∀ h ∈ allH, ∀ h' ∈ allH, h ≠ h' → key h = key h' →
      (h, h') ∈ samePairs ∨ (h', h) ∈ samePairs := by decide
  exact H h (control_complete h hl) h' (control_complete h' hl') hne hk

theorem S3 : ∀ x : Int,
    isum ((samePairs.filter (fun p => decide ((endVertex p.1).1 = x))).map
      (fun p => sigma p.1 * sigma p.2)) = 0 := by
  intro x
  rw [samePairs_eq]
  have e1 : (endVertex [true, false, true, false, true]).1 = 1 := by decide
  have e2 : (endVertex [true, false, true, false, false]).1 = -1 := by decide
  have e3 : (endVertex [false, true, true, false, true]).1 = 1 := by decide
  have e4 : (endVertex [false, true, true, false, false]).1 = -1 := by decide
  simp only [List.filter, e1, e2, e3, e4]
  by_cases h1 : (1 : Int) = x
  · subst h1; decide
  · by_cases h2 : (-1 : Int) = x
    · subst h2; decide
    · simp [h1, h2]; rfl

/-- per-class reading fails: each nontrivial class is one pair with product ±1 -/
theorem S3_per_class_not_zero :
    (∀ p ∈ samePairs, sigma p.1 * sigma p.2 = 1 ∨ sigma p.1 * sigma p.2 = -1) ∧
    (∀ k ∈ allH.map key, (allH.filter (fun h => decide (key h = k))).length ≤ 2) := by decide

/-! S4 -/
theorem S4 : ∃ h ∈ allH, ∃ h' ∈ allH, h ≠ h' ∧ key h = key h' :=
  ⟨[true, false, true, false, true], by decide, [true, false, false, true, true], by decide,
   by decide, by decide⟩

#print axioms control_count
#print axioms control_complete
#print axioms S1
#print axioms S2
#print axioms samePairs_eq
#print axioms samePairs_complete
#print axioms S3
#print axioms S3_per_class_not_zero
#print axioms S4
