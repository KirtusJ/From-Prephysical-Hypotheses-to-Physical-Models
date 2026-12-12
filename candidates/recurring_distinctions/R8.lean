import Mathlib

/- The stipulated R8 candidate. The finite structure below is a
representative. Classification of all matchings is checked separately. -/
namespace R8

abbrev E := Fin 8
def mate (x : E) : E := ![1,0,4,7,2,6,5,3] x
def adv (x : E) (swap : Bool) := if swap then mate (x+1) else x+1
def walk (x : E) (p : Bool × Bool × Bool) : E :=
  adv (adv (adv x p.1) p.2.1) p.2.2
def two (x : E) : Finset E :=
  {adv (adv x false) false, adv (adv x false) true,
   adv (adv x true) false, adv (adv x true) true}
def mark (x : E) : Bool := decide (two (x+1) = two (mate x+1))
def code (x : E) := (mark (x-1), mark x, mark (x+1))
def next : Bool × Bool × Bool → Bool × Bool × Bool
  | (a,b,c) => (b,c,xor a (b || !c))

theorem pairing : ∀ x, mate (mate x) = x ∧ mate x ≠ x := by decide

set_option maxHeartbeats 2000000 in
theorem reach : ∀ x : E, ∀ y : E,
    (Finset.univ.filter fun p : Bool × Bool × Bool => walk x p = y).card = 1 := by
  decide +kernel

set_option maxHeartbeats 2000000 in
theorem decode : ∀ x : E, code x =
    ![(false,false,false),(false,false,true),(false,true,false),(true,false,true),
      (false,true,true),(true,true,true),(true,true,false),(true,false,false)] x := by
  decide +kernel

theorem factors : Function.Bijective code := by
  constructor
  · intro x y
    rw [decode, decode]
    fin_cases x <;> fin_cases y <;> decide
  · rintro ⟨a,b,c⟩
    cases a <;> cases b <;> cases c <;> simp only [decode] <;> decide

theorem shifts (x : E) : code (x+1) = next (code x) ∧
    code (mate x) = ((code x).1,(code x).2.1, !(code x).2.2) := by
  simp only [decode]
  fin_cases x <;> decide

theorem conditional (x : E) :
    ((code (x+1)).2.2 = (code (mate x+1)).2.2 ↔ (code x).2.1 = true) := by
  simp only [decode]
  fin_cases x <;> decide

theorem singles (x : E) : code x = (false,false,false) ↔ x = 0 := by
  rw [decode]
  fin_cases x <;> decide

/-- On integer addresses, every finite reader repeats. -/
def period (k : ℕ) : ℤ := 8^k

theorem compatible (t : ℤ) (k l : ℕ) (h : k ≤ l) :
    t % period l % period k = t % period k := by
  apply Int.emod_emod_of_dvd
  exact pow_dvd_pow 8 h

theorem repeat_read {A : Type} (f : ℤ → A) (t : ℤ) (k l : ℕ) (h : k ≤ l) :
    f ((t + period l) % period k) = f (t % period k) := by
  rw [← compatible (t + period l) k l h, Int.add_emod_right, compatible t k l h]

theorem no_fresh {A : Type} (f : ℤ → A) (t : ℤ) (k : ℕ)
    (n : ℕ) :
    (fun j : Fin n => f ((t + period k + j.val) % period k)) =
    (fun j : Fin n => f ((t + j.val) % period k)) := by
  funext j
  rw [add_right_comm t (period k) (j.val : ℤ), repeat_read f _ k k le_rfl]

theorem carry (k : ℕ) :
    (-1 : ℤ) % period (k+1) = period (k+1)-1 ∧
    (0 : ℤ) % period (k+1) = 0 := by
  have h : 0 < period (k+1) := by unfold period; positivity
  constructor
  · rw [← Int.add_emod_right]
    rw [Int.emod_eq_of_lt (by omega) (by omega)]
    omega
  · simp

/-- CHSH losses under a fixed reference law and three TV changes.
The three r's are the counterfactual loss rates in the reference law.
The three l's are the loss rates under their own setting laws. -/
theorem diameter (l₀ l₁ l₂ l₃ r₁ r₂ r₃ δ : ℝ)
    (href : 1 ≤ l₀ + r₁ + r₂ + r₃)
    (h₁ : r₁ ≤ l₁ + δ) (h₂ : r₂ ≤ l₂ + δ) (h₃ : r₃ ≤ l₃ + δ) :
    4 - 2*(l₀ + l₁ + l₂ + l₃) ≤ 2 + 6*δ := by linarith

theorem loss (a b c d : Bool) :
    (xor a c = true ∨ xor a d = true ∨ xor b c = true ∨ xor b d = false) := by
  cases a <;> cases b <;> cases c <;> cases d <;> decide

end R8
#print axioms R8.pairing
#print axioms R8.reach
#print axioms R8.decode
#print axioms R8.factors
#print axioms R8.shifts
#print axioms R8.conditional
#print axioms R8.singles
#print axioms R8.compatible
#print axioms R8.repeat_read
#print axioms R8.no_fresh
#print axioms R8.carry
#print axioms R8.diameter
#print axioms R8.loss
