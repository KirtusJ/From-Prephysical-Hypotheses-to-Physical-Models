import Std
namespace ReportQueue

-- The difference of two sample columns obeys these same equations.
def differences (v : Nat → Int → Bool) : Prop :=
  ∀ k u, v (k+1) u = xor (v k (u-1)) (v k (u+1))

private theorem cancel (a b c d : Bool) (h : xor a b = xor c d)
    (eq : a = d) : b = c := by
  cases a <;> cases b <;> cases c <;> cases d <;> simp_all

private theorem twoStep {P : Nat → Prop} (n : Nat) (zero : P 0) (one : P 1)
    (more : ∀ i, P i → P (i+1) → P (i+2)) : P n := by
  suffices P n ∧ P (n+1) from this.left
  induction n with
  | zero => exact ⟨zero, one⟩
  | succ i ih => exact ⟨ih.right, more i ih.left ih.right⟩

-- At a selected center the complete two X rows agree, hence every
-- difference there is zero. Recover equality under reflection.
theorem reflectAt {v : Nat → Int → Bool} {R : Nat} {u : Int}
    (diff : differences v) (rows : ∀ k ≤ R, v k u = false)
    (j k : Nat) (h : k + j ≤ R) :
    v k (u + j) = v k (u - j) := by
  induction j using twoStep generalizing k with
  | zero => simp
  | one =>
    have e := rows (k+1) h
    rw [diff] at e
    change v k (u + 1) = v k (u - 1)
    revert e
    cases v k (u-1) <;> cases v k (u+1) <;> decide
  | more j a b =>
    have eq := b (k+1) (by omega)
    rw [diff,diff] at eq
    rw [show u + (↑(j+1) : Int) - 1 = u + j by omega,
        show u - (↑(j+1) : Int) + 1 = u - j by omega] at eq
    rw [show u + (↑(j+1) : Int) + 1 = u + (↑(j+2) : Int) by omega,
        show u - (↑(j+1) : Int) - 1 = u - (↑(j+2) : Int) by omega] at eq
    exact cancel _ _ _ _ eq (a k (by omega))

theorem symmetric {v : Nat → Int → Bool} {R : Nat} {u : Int}
    (diff : differences v) (rows : ∀ k ≤ R, v k u = false)
    (t : Int) (lo : u - R ≤ t) (hi : t ≤ u + R) :
    v 0 t = v 0 (2*u-t) := by
  by_cases h : u ≤ t
  · have e := reflectAt diff rows (t-u).toNat 0 (by omega)
    rw [show u + (↑(t-u).toNat : Int) = t by omega,
        show u - (↑(t-u).toNat : Int) = 2*u-t by omega] at e
    exact e
  · have e := reflectAt diff rows (u-t).toNat 0 (by omega)
    rw [show u - (↑(u-t).toNat : Int) = t by omega,
        show u + (↑(u-t).toNat : Int) = 2*u-t by omega] at e
    exact e.symm

theorem periodic {v : Nat → Int → Bool} {R : Nat} {a b : Int}
    (diff : differences v)
    (left : ∀ k ≤ R, v k a = false) (right : ∀ k ≤ R, v k b = false)
    (ab : a ≤ b) (t : Int) (lo : a - R ≤ t) (hi : t + 2*(b-a) ≤ b + R) :
    v 0 t = v 0 (t + 2*(b-a)) := by
  rw [symmetric diff left t lo (by omega),symmetric diff right (2*a-t) (by omega) (by omega),
      show 2*b-(2*a-t)=t+2*(b-a) by omega]

-- All memory states are allowed as starts. A word with a distinguishing
-- continuation cannot share any reached state with its competitor.
def run {S : Type} (step : S → Bool → S) (s : S) (xs : List Bool) : S :=
  xs.foldl step s

theorem separate {S O : Type} (step : S → Bool → S) (out : S → O)
    (p q tail : List Bool) (x y : O) (ne : x ≠ y)
    (hp : ∀ s, out (run step s (p ++ tail)) = x)
    (hq : ∀ s, out (run step s (q ++ tail)) = y)
    (s t : S) : run step s p ≠ run step t q := by
  intro eq
  apply ne
  rw [← hp s, ← hq t]
  unfold run at *
  rw [List.foldl_append,List.foldl_append,eq]

-- Causal independence of trailing delay lets correctness on one valid
-- continuation force correctness for every completion of a window.
theorem unrestricted {S O : Type} (step : S → Bool → S) (out : S → O)
    (f : List Bool → O) (n d : Nat)
    (ok : ∀ w : List Bool, w.length = n → ∃ z : List Bool, z.length = d ∧
           ∀ s, out (run step s (w ++ z)) = f w)
    (lag : ∀ s w z u, List.length w = n → List.length z = d → List.length u = d →
           out (run step s (w ++ z)) = out (run step s (w ++ u)))
    (s : S) (before w z : List Bool) (hw : w.length = n) (hz : z.length = d) :
    out (run step s (before ++ (w ++ z))) = f w := by
  obtain ⟨u, hu, e⟩ := ok w hw
  have h : run step s (before ++ (w ++ z)) = run step (run step s before) (w ++ z) :=
    List.foldl_append
  rw [h,lag _ _ _ _ hw hz hu,e]

#print axioms reflectAt
#print axioms periodic
#print axioms separate
#print axioms unrestricted
end ReportQueue
