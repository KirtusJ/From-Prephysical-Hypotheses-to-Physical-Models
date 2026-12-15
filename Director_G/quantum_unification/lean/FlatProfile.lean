import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace FlatProfile

/- A sequence represents a radial power series with nth term
a(n) r^(2n)/(2n+1)!. The Laplacian shifts n to n+1. -/
def series (u : ℝ) : ℕ → ℝ := fun n => u^n

def core (u v j : ℝ) : ℕ → ℝ
  | 0 => 0
  | n+1 => v*core u v j n + j*u^n

def image (u : ℝ) (f : ℕ → ℝ) : ℕ → ℝ := fun n => u*f n - f (n+1)

def evolve (u : ℝ) (f : ℕ → ℝ) : ℕ → ℕ → ℝ
  | 0 => f
  | t+1 => image u (evolve u f t)

theorem unit (u : ℝ) : image u (series u) = fun _ => 0 := by
  funext n
  unfold image series
  rw [pow_succ]
  ring

theorem divided (u v j : ℝ) (n : ℕ) :
    (v-u)*core u v j n = j*(v^n-u^n) := by
  induction n with
  | zero => simp [core]
  | succ n ih =>
    rw [core, pow_succ, pow_succ]
    linear_combination v*ih

theorem first_image (u v j : ℝ) (n : ℕ) :
    image u (core u v j) n = -j*v^n := by
  unfold image
  rw [core]
  linear_combination -(divided u v j n)

theorem pressure_image (u v j : ℝ) (n : ℕ) :
    image v (core u v j) n = -j*u^n := by
  unfold image
  rw [core]
  ring

theorem higher (u v j : ℝ) (t n : ℕ) :
    evolve u (image v (core u v j)) (t+1) n = 0 := by
  induction t generalizing n with
  | zero =>
    rw [evolve, evolve]
    change u * image v (core u v j) n - image v (core u v j) (n+1) = 0
    rw [pressure_image, pressure_image, pow_succ]
    ring
  | succ t ih =>
    rw [evolve]
    exact (show u * evolve u (image v (core u v j)) (t+1) n -
      evolve u (image v (core u v j)) (t+1) (n+1) = 0 by rw [ih, ih]; ring)

theorem zero_mass (j : ℝ) (n : ℕ) :
    core 0 0 j (n+1) = if n = 0 then j else 0 := by
  cases n <;> simp [core]

theorem mismatch (u v w j : ℝ) :
    evolve u (image w (core u v j)) 1 0 = j*(v-w) := by
  norm_num [evolve, image, core]
  ring

theorem mass_operator (u j : ℝ) (n : ℕ) :
    image u (core u (3*u/2) j) n + u/2 * core u (3*u/2) j n =
       -j*u^n := by
  have h := pressure_image u (3*u/2) j n
  unfold image at h ⊢
  linarith

#print axioms unit
#print axioms divided
#print axioms first_image
#print axioms pressure_image
#print axioms higher
#print axioms zero_mass
#print axioms mismatch
#print axioms mass_operator
end FlatProfile
