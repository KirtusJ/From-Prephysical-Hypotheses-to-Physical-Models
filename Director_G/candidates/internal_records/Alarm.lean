import Mathlib

namespace Alarm

inductive Color where
  | A | B | C
  deriving DecidableEq, Fintype
open Color
abbrev State := Fin 3

def act : Color → State → State
  | A, s => s
  | B, s => if s = 0 then 0 else if s = 1 then 2 else 1
  | C, s => s + 1

def pulse : Color → State → Bool
  | A, _ => false
  | B, s => s == 2
  | C, s => s == 1

def safe (x : Color) (s : State) : Prop :=
  (x = B ∧ s ≠ 2) ∨ (x = C ∧ s ≠ 1)

instance (x : Color) (s : State) : Decidable (safe x s) := by
  unfold safe
  infer_instance

theorem injective : ∀ x s t, act x s = act x t → s = t := by decide
theorem ready : ∀ x, x ≠ A → safe x 0 := by decide
theorem alternate : ∀ x y s, safe x s → x ≠ y → y ≠ A →
    pulse x s = false ∧ safe y (act x s) := by decide
theorem skip : ∀ s, pulse A s = false ∧ act A s = s := by decide

def fired : List Color → State → Bool
  | [], _ => false
  | h :: t, s => pulse h s || fired t (act h s)

theorem universal : ∀ s, fired [C, C, A, C] s = true ∧
    fired [C, A, C, C] s = true := by decide

/- For two states any symbol that moves the initial state is a flip.
   Upon such a first letter x, every state-true pair (true,y)
   for y different from x is on an ideal two-letter prefix.
   If x is the only flip, then x y z x reaches (true,x). -/
theorem flip (f : Bool → Bool) (hf : Function.Injective f)
    (moves : f false = true) : f true = false := by
  cases h : f true with
  | false => rfl
  | true => cases hf (moves.trans h.symm)

theorem binary (f : Color → Bool → Bool) (p : Color → Bool → Bool)
    (init : ∀ a, p a false = false)
    (pair : ∀ a b, a ≠ b → p b (f a false) = false)
    (wrap : ∀ a b c, a ≠ b → a ≠ c → b ≠ c →
      p a (f c (f b (f a false))) = false)
    (rev : ∀ a, Function.Injective (f a)) :
    (∀ a, f a false = false) ∨ (∀ a s, p a s = false) := by
  by_cases h : ∀ a, f a false = false
  · exact .inl h
  right
  push_neg at h
  obtain ⟨a, ha⟩ := h
  have move : f a false = true := by cases hh : f a false <;> first | rfl | exact (ha hh).elim
  intro b s
  cases s with
  | false => exact init b
  | true =>
    by_cases hm : ∃ x, x ≠ b ∧ f x false = true
    · obtain ⟨x, hxb, hx⟩ := hm
      rw [← hx]
      exact pair x b hxb
    have ab : a = b := Classical.byContradiction fun e => hm ⟨a,e,move⟩
    subst b
    have fixed (x : Color) (hx : a ≠ x) : f x true = true := by
      have no : f x false ≠ true := fun e => hm ⟨x,Ne.symm hx,e⟩
      have fx : f x false = false := by cases e : f x false <;> first | rfl | exact (no e).elim
      cases u : f x true with
      | true => rfl
      | false => cases rev x (fx.trans u.symm)
    have other : ∀ t : Color, ∃ x y, t ≠ x ∧ t ≠ y ∧ x ≠ y := by decide
    obtain ⟨x,y,hx,hy,hxy⟩ := other a
    simpa only [move, fixed x hx, fixed y hy] using wrap a x y hx hy hxy

#print axioms injective
#print axioms ready
#print axioms alternate
#print axioms skip
#print axioms universal
#print axioms flip
#print axioms binary
end Alarm
