import Std

/- Inverse partial-sum clock for Q13.C. Work with the ceiling log₂ p
of the positive spectral sums, clamped below by zero. The analytic inputs
are  p(j) ≤ 3j+1  and  p(j+1) ≤ p(j)+4. All thresholds are integral.
L is the target scale. Iterate only up to L to include a bounded sum. -/
namespace WindowClock

def last (p : Nat → Nat) (a : Nat) : Nat → Nat
 | 0 => 0
 | k+1 => if p (k+1) ≤ a then k+1 else last p a k

def stepAt (p : Nat → Nat) (L h n : Nat) := last p (7*n/2+h) L

def run (u : Nat → Nat) (s : Nat) : Nat → Nat
 | 0 => s
 | t+1 => u (run u s t)

variable {p : Nat → Nat} {a b L h n : Nat}

theorem fit (p : Nat → Nat) (a L j : Nat) (hj : j ≤ L) (ok : p j ≤ a) :
    j ≤ last p a L := by
  induction L with
  | zero => exact hj
  | succ k ih =>
    rw [last]
    split
    · exact hj
    · rename_i bad
      apply ih
      by_cases e : j = k+1
      · subst j; exact False.elim (bad ok)
      · omega

theorem good (p : Nat → Nat) (a L : Nat) (ok : p 0 ≤ a) :
    last p a L ≤ L ∧ p (last p a L) ≤ a := by
  induction L with
  | zero => exact ⟨Nat.le_refl 0,ok⟩
  | succ k ih =>
    rw [last]
    split
    · exact ⟨Nat.le_refl _, by assumption⟩
    · exact ⟨Nat.le_succ_of_le ih.1,ih.2⟩

theorem mono (p : Nat → Nat) (a b L : Nat) (hab : a ≤ b) (ok : p 0 ≤ a) :
    last p a L ≤ last p b L :=
  fit p b L _ (good p a L ok).1 (Nat.le_trans (good p a L ok).2 hab)

theorem step (rate : ∀ j, p j ≤ 3*j+1) (start : 16 ≤ n)
    (_goal : 16 ≤ L) :
    stepAt p L h n = L ∨ 13*n+3*h ≤ 12*stepAt p L h n := by
  let j := min L ((13*n+3*h+11)/12)
  have v : j ≤ L := by unfold j; omega
  have f : p j ≤ 7*n/2+h := by
    specialize rate j
    unfold j at *
    omega
  have z : p 0 ≤ 7*n/2+h := by specialize rate 0; omega
  unfold stepAt
  have r := fit p _ L _ v f
  have t := (good p _ L z).1
  unfold j at r
  omega

theorem pad (jump : ∀ j, p (j+1) ≤ p j + 4) (i q : Nat) :
    p (i+q) ≤ p i + 4*q := by
  induction q with
  | zero => simp
  | succ q ih =>
    rw [Nat.add_succ]
    have z := jump (i+q)
    change p (i+q+1) ≤ _
    omega

/-- Ten indices of safety margin after the first high-cost scale. -/
theorem price (jump : ∀ j, p (j+1) ≤ p j + 4)
    (early : p n ≤ a) : p (n+1+10) ≤ a + 44 := by
  have z := pad jump n 11
  change p (n+11) ≤ a+44
  omega

theorem advance (rate : ∀ j, p j ≤ 3*j+1) (start : 16 ≤ n)
    (goal : 16 ≤ L) (h : Nat) (t : Nat) :
    let y := run (stepAt p L h) n t
    y = L ∨ 12*n+t*(n+h) ≤ 12*y := by
  induction t with
  | zero => simp [run]
  | succ t ih =>
    let y := run (stepAt p L h) n t
    change y = L ∨ 12*n + t*(n+h) ≤ 12*y at ih
    have ys : 16 ≤ y := by omega
    have v := step (h:=h) rate ys goal
    change (stepAt p L h) y = L ∨ 12*n+(t+1)*(n+h) ≤ 12*(stepAt p L h y)
    have lastBound : stepAt p L h y ≤ L :=
      (good p _ L (by have z := rate 0; omega : p 0 ≤ 7*y/2+h)).1
    rw [Nat.succ_mul t (n+h)]
    omega

theorem repeatBound (u : Nat → Nat) (n j k : Nat) :
    run u n (j+k) = run u (run u n j) k := by
  induction k with
  | zero => rfl
  | succ k ih => exact congrArg u ih

/-- One conservative insertion scale, including its last safety strip,
is passed in a bounded number of upper steps. No regular spacing of
the jumps of p is needed. -/
theorem overtake (rate : ∀ j, p j ≤ 3*j+1) (start : 16 ≤ n)
    (goal : 16 ≤ L) (h P j : Nat) (ok : j ≤ L)
    (cap : p j ≤ P*(n+h)+44) :
    j ≤ run (stepAt p L h) n (12*(P+2)+1) := by
  let y := run (stepAt p L h) n (12*(P+2))
  have ih := advance rate start goal h (12*(P+2))
  change y = L ∨ 12*n+12*(P+2)*(n+h) ≤ 12*y at ih
  change j ≤ last p (7*y/2+h) L
  rcases ih with e|e
  · apply fit _ _ _ _ ok
    have b := rate j
    omega
  · apply fit _ _ _ _ ok
    rw [Nat.mul_assoc,Nat.add_mul] at e
    omega

theorem dominate (rate : ∀ j, p j ≤ 3*j+1)
    (goal : 16 ≤ L) (h P : Nat) (v : Nat → Nat)
    (valid : ∀ i, 16 ≤ v i ∧ v (i+1) ≤ L ∧ p (v (i+1)) ≤ P*(v i+h)+44)
    (base : v 0 ≤ n) (t : Nat) :
    v t ≤ run (stepAt p L h) n (t*(12*(P+2)+1)) := by
  induction t with
  | zero => simpa [run] using base
  | succ t ih =>
    obtain ⟨lo,hi,c⟩ := valid t
    rw [Nat.succ_mul,repeatBound]
    exact overtake rate (Nat.le_trans lo ih) goal h P _ hi
      (Nat.le_trans c (Nat.add_le_add_right
        (Nat.mul_le_mul_left P (Nat.add_le_add_right ih h)) 44))

#print axioms fit
#print axioms good
#print axioms mono
#print axioms step
#print axioms pad
#print axioms price
#print axioms advance
#print axioms repeatBound
#print axioms overtake
#print axioms dominate
end WindowClock
