import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic

namespace ChargeBound

/- The signed measures use all scalar test functions, including point indicators.
   Coordinates and numerical normalization are defined in Hypercharge.md. -/

def doublets (a e g : ℝ) : Prop :=
  ∀ f : ℝ → ℝ, -f a + f e + 3 * f g = 3 * f 1

def triplets (a c d e g : ℝ) : Prop :=
  ∀ f : ℝ → ℝ, 2 * f (a + d) + 3 * f (a + g) + 3 * f (c + g) +
    f (d + e) - 3 * f (d + g) = 3 * f 2 + 3 * f (-4)

theorem first_atoms {a e g : ℝ} (h : doublets a e g) :
    g = 1 ∧ e = a := by
  have hp := h (fun x => if x = 1 then 1 else 0)
  have hg : g = 1 := by
    by_contra ng
    simp only [if_pos, ng, if_false] at hp
    split_ifs at hp <;> norm_num at hp
  have h1 := h (fun x => x)
  exact ⟨hg, by linarith⟩

def match3 (a c d : ℝ) : Prop :=
  ∀ f : ℝ → ℝ, f (a + d) + f (a + 1) + f (c + 1) = f (d + 1) + f 2 + f (-4)

theorem merge {a c d e g : ℝ} (q : doublets a e g) (p : triplets a c d e g) :
    match3 a c d := by
  obtain ⟨rfl, rfl⟩ := first_atoms q
  intro f
  have h := p f
  rw [add_comm d e] at h
  linarith

theorem covers {a c d : ℝ} (m : match3 a c d) :
    a = 1 ∨ a = d ∨ c = d := by
  have hp := m (fun x => if x = d + 1 then 1 else 0)
  by_cases h : a + d = d + 1
  · exact Or.inl (by linarith)
  by_cases k : a + 1 = d + 1
  · exact Or.inr (Or.inl (by linarith))
  by_cases l : c + 1 = d + 1
  · exact Or.inr (Or.inr (by linarith))
  simp only [h, k, l, if_false, ite_true] at hp
  split_ifs at hp <;> norm_num at hp

theorem solutions {a b c d e g : ℝ}
    (s : a + b + c + d + e + g = 0) (q : doublets a e g) (p : triplets a c d e g) :
    g = 1 ∧ e = a ∧ b = 2 - d ∧ c = -3 - 2*a ∧
    (a = 1 ∨ (a = -2 ∧ d = -2) ∨ (a = -5 ∧ d = 7)) := by
  obtain ⟨hg, he⟩ := first_atoms q
  have m := merge q p
  have t := m (fun x => x)
  have z : c = -3 - 2*a := by linarith
  refine ⟨hg, he, by linarith, z, ?_⟩
  have v := m (fun x => x^2)
  rcases covers m with h | h | h
  · exact Or.inl h
  · rw [← h, z] at v
    have u : (a-1)*(a+2) = 0 := by linarith
    rcases mul_eq_zero.mp u with j | j
    · exact Or.inl (by linarith)
    · exact Or.inr (Or.inl ⟨by linarith, by linarith⟩)
  · rw [← h, z] at v
    have u : (a-1)*(a+5) = 0 := by linarith
    rcases mul_eq_zero.mp u with j | j
    · exact Or.inl (by linarith)
    · exact Or.inr (Or.inr ⟨by linarith, by linarith⟩)

/- The hidden squared norm after adding x H1 + z H3. -/
def feasible (p r n : ℝ) : Prop :=
  ∀ x z : ℝ, 0 ≤ n - 2*p*x - 2*r*z + 2*x^2 - 6*x*z + 6*z^2

noncomputable def cost (p r : ℝ) := 2*p^2 + 2*p*r + 2*r^2/3

theorem hidden_bound (p r n : ℝ) : feasible p r n ↔ cost p r ≤ n := by
  constructor
  · intro h
    have w := h (2*p+r) (p+2*r/3)
    unfold cost
    linarith
  · intro h x z
    unfold cost at h
    have m := sq_nonneg (z-p-2*r/3)
    have k := sq_nonneg (2*(x-2*p-r)-3*(z-p-2*r/3))
    linarith

def mass (a b c d e g n : ℝ) : Prop :=
  -b - d + 2*g = 0 ∧ feasible (a+d-e-g) (2*b-c-3*d+3*e-g) n

noncomputable def level (a b c d e g n : ℝ) := (a^2+b^2+c^2+d^2+e^2+g^2+n)/18

theorem line_min (d n : ℝ) (m : mass 1 (2-d) (-5) d 1 1 n) :
    95/48 + 16/27*(d-37/16)^2 ≤ level 1 (2-d) (-5) d 1 1 n := by
  have hm := (hidden_bound _ _ _).mp m.2
  unfold cost at hm
  unfold level
  linarith

theorem second_min (n : ℝ) (m : mass (-2) 4 1 (-2) (-2) 1 n) :
    2 ≤ level (-2) 4 1 (-2) (-2) 1 n := by
  have hm := (hidden_bound _ _ _).mp m.2
  unfold cost at hm
  unfold level
  linarith

theorem third_min (n : ℝ) (m : mass (-5) (-5) 7 7 (-5) 1 n) :
    257/3 ≤ level (-5) (-5) 7 7 (-5) 1 n := by
  have hm := (hidden_bound _ _ _).mp m.2
  unfold cost at hm
  unfold level
  linarith

theorem quark_bound {a b c d e g n : ℝ}
    (s : a + b + c + d + e + g = 0) (q : doublets a e g) (p : triplets a c d e g)
    (m : mass a b c d e g n) : 95/48 ≤ level a b c d e g n := by
  obtain ⟨hg, he, hb, hc, h⟩ := solutions s q p
  rw [hg, he, hb, hc] at m ⊢
  rcases h with h | ⟨h,k⟩ | ⟨h,k⟩
  · rw [h] at m ⊢
    norm_num at m ⊢
    linarith [line_min d n m, sq_nonneg (d-37/16)]
  · rw [h,k] at m ⊢
    norm_num at m ⊢
    linarith [second_min n m]
  · rw [h,k] at m ⊢
    norm_num at m ⊢
    linarith [third_min n m]

def leptons (a b c d e g : ℝ) : Prop :=
  ∀ f : ℝ → ℝ, 6*f (a+b+e) - 3*f (a+b+g) + 6*f (a+c+g) + 3*f (a+d+g)
    - 3*f (a+e+g) + 3*f (b+c+d) - 3*f (b+c+e) - 6*f (b+d+e)
    + 3*f (c+d+e) - 6*f (c+d+g) = 3*f (-3) - 3*f 3

theorem weak_line (d : ℝ) (w : leptons 1 (2-d) (-5) d 1 1) : d = 1 := by
  have h := w (fun x => x^3)
  have hv : (d-1)*(d-1) = 0 := by linarith
  rcases mul_eq_zero.mp hv with k | k <;> linarith

theorem joint_choices {a b c d e g : ℝ}
    (s : a + b + c + d + e + g = 0) (q : doublets a e g) (p : triplets a c d e g)
    (w : leptons a b c d e g) :
    (a=1 ∧ b=1 ∧ c= -5 ∧ d=1 ∧ e=1 ∧ g=1) ∨
    (a= -2 ∧ b=4 ∧ c=1 ∧ d= -2 ∧ e= -2 ∧ g=1) := by
  obtain ⟨hg, he, hb, hc, h⟩ := solutions s q p
  rw [hg, he, hb, hc] at w
  rcases h with h | ⟨h,k⟩ | ⟨h,k⟩
  · rw [h] at w
    norm_num at w
    have hd := weak_line d w
    left
    exact ⟨h, by linarith, by linarith, hd, by linarith, hg⟩
  · right
    exact ⟨h, by linarith, by linarith, k, by linarith, hg⟩
  · rw [h,k] at w
    have bad := w (fun x => x^3)
    norm_num at bad

theorem joint_bound {a b c d e g n : ℝ}
    (s : a + b + c + d + e + g = 0) (q : doublets a e g) (p : triplets a c d e g)
    (w : leptons a b c d e g) (m : mass a b c d e g n) :
    2 ≤ level a b c d e g n ∧ (a=1 → 3 ≤ level a b c d e g n) := by
  rcases joint_choices s q p w with ⟨rfl,rfl,rfl,rfl,rfl,rfl⟩ | ⟨rfl,rfl,rfl,rfl,rfl,rfl⟩
  · have t := line_min 1 n (by norm_num; exact m)
    norm_num at t
    constructor
    · linarith
    · intro _
      linarith
  · exact ⟨second_min n m, by norm_num⟩

theorem quarks_attained :
    (1 - 5/16 - 5 + 37/16 + 1 + 1 : ℝ) = 0 ∧
    doublets 1 1 1 ∧ triplets 1 (-5) (37/16) 1 1 ∧
    mass 1 (-5/16) (-5) (37/16) 1 1 (279/128) ∧
    level 1 (-5/16) (-5) (37/16) 1 1 (279/128) = 95/48 := by
  refine ⟨by norm_num, ?_, ?_, ?_, ?_⟩
  · intro f
    ring
  · intro f
    rw [add_comm (37/16) 1]
    norm_num
    ring
  · norm_num [mass, hidden_bound, cost]
  · norm_num [level]

theorem joint_attained :
    (-2+4+1-2-2+1 : ℝ) = 0 ∧ doublets (-2) (-2) 1 ∧ triplets (-2) 1 (-2) (-2) 1 ∧
    leptons (-2) 4 1 (-2) (-2) 1 ∧ mass (-2) 4 1 (-2) (-2) 1 6 ∧
    level (-2) 4 1 (-2) (-2) 1 6 = 2 := by
  refine ⟨by norm_num, ?_, ?_, ?_, ?_, ?_⟩
  · intro f
    ring
  · intro f
    norm_num
    ring
  · intro f
    norm_num
    ring
  · norm_num [mass, hidden_bound, cost]
  · norm_num [level]

theorem second_joint :
    (1+1-5+1+1+1 : ℝ) = 0 ∧ doublets 1 1 1 ∧ triplets 1 (-5) 1 1 1 ∧
    leptons 1 1 (-5) 1 1 1 ∧ mass 1 1 (-5) 1 1 1 24 ∧
    level 1 1 (-5) 1 1 1 24 = 3 := by
  refine ⟨by norm_num, ?_, ?_, ?_, ?_, ?_⟩
  · intro f
    ring
  · intro f
    norm_num
    ring
  · intro f
    norm_num
    ring
  · norm_num [mass, hidden_bound, cost]
  · norm_num [level]

/- Any extra charge test includes this particular indicator. -/
theorem negative_atom :
    ∃ f : ℝ → ℝ, (∀ x, 0 ≤ f x) ∧ -f 0 + f 1 + 3 * f 1 < 0 := by
  refine ⟨fun x => if x = 0 then 1 else 0, ?_, ?_⟩
  · intro x
    by_cases h : x = 0 <;> norm_num [h]
  · norm_num

#print axioms first_atoms
#print axioms merge
#print axioms covers
#print axioms solutions
#print axioms hidden_bound
#print axioms line_min
#print axioms second_min
#print axioms third_min
#print axioms quark_bound
#print axioms weak_line
#print axioms joint_choices
#print axioms joint_bound
#print axioms quarks_attained
#print axioms joint_attained
#print axioms second_joint
#print axioms negative_atom

end ChargeBound
