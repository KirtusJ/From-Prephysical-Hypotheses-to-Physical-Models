import Std
namespace DarkRead
abbrev Film := Int → Int → Bool
def Law (f : Film) : Prop :=
  ∀ t j, f t (j-1) = xor (f (t-1) j) (f (t+1) j)

-- A pair of consecutive rows, one period wide, follows from 2m past samples.
theorem past {f g : Film} (hf : Law f) (hg : Law g) (m : Int)
    (h : ∀ t, 1-2*m ≤ t → t ≤ 0 → f t 0 = g t 0)
    (j : Nat) (t : Int) (lo : 1-2*m+j ≤ t) (hi : t ≤ -(j:Int)) :
    f t (-(j:Int)) = g t (-(j:Int)) := by
  induction j generalizing t with
  | zero => simpa using h t (by omega) (by omega)
  | succ j ih =>
    rw [show -(↑(j+1 : Nat):Int) = -(j:Int)-1 by omega, hf, hg]
    rw [ih (t-1) (by omega) (by omega),ih (t+1) (by omega) (by omega)]

theorem recover {f g : Film} (hf : Law f) (hg : Law g) (m : Int)
    (h : ∀ t, 1-2*m ≤ t → t ≤ 0 → f t 0 = g t 0)
    (j : Nat) (hj : (j:Int) < m) :
    f (-m) (-(j:Int)) = g (-m) (-(j:Int)) ∧
    f (1-m) (-(j:Int)) = g (1-m) (-(j:Int)) := by
  constructor <;> apply past hf hg m h <;> omega

-- A single hidden perturbation to the previous rail at +1.
-- Indices are on the line. Restrict the conclusion to the pre-wrap cone.
def Step (d : Nat → Int → Bool) : Prop :=
  ∀ t j, d (t+2) j = xor (d (t+1) (j-1)) (d t j)

theorem lightcone (d : Nat → Int → Bool) (hd : Step d) (m : Int)
    (init : ∀ j, 1-m < j → j < m → d 0 j = decide (j = 1))
    (blank : ∀ j, d 1 j = false)
    (t : Nat) (ht : (t:Int) < m) :
    (∀ j, 1-m+(t:Int) ≤ j → j ≤ 0 → d (t+1) j = false) ∧
    (0 < t → d (t+1) t = true) ∧
    (∀ j, (t:Int) < j → j < m → d (t+1) j = false) := by
  induction t using Nat.strongRecOn with
  | ind t ih =>
    match t with
    | 0 => exact ⟨fun j _ _ => blank j,by omega,fun j _ _ => blank j⟩
    | 1 =>
      constructor
      · intro j lo hi
        rw [hd 0 j, blank, init j (by omega) (by omega)]
        simp [show j ≠ 1 by omega]
      · constructor
        · intro _
          rw [hd 0, blank, init _ (by omega) (by omega)]
          decide
        · intro j lo hi
          rw [hd 0, blank, init _ (by omega) (by omega)]
          simp [show j ≠ 1 by omega]
    | t+2 =>
      have p := ih (t+1) (by omega) (by omega)
      have q := ih t (by omega) (by omega)
      constructor
      · intro j lo hi
        rw [hd (t+1), p.1 (j-1) (by omega) (by omega), q.1 j (by omega) (by omega)]
        rfl
      · constructor
        · intro _
          have front := p.2.1 (by omega)
          rw [hd (t+1),show (↑(t+2 : Nat):Int)-1 = ↑(t+1:Nat) by omega, front,
              q.2.2 _ (by omega) (by omega)]
          rfl
        · intro j lo hi
          rw [hd (t+1), p.2.2 _ (by omega) (by omega), q.2.2 _ (by omega) (by omega)]
          rfl

#print axioms recover
#print axioms lightcone
end DarkRead
