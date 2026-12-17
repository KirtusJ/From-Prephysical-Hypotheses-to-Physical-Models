import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic.FieldSimp

/- Terminal moment identity for the finite two-label problem.
   At level n only z = a-b with a+b = n is used. Functions are extended
   arbitrarily away from reachable pairs. The averaging recursion is
   algebraic. This file assumes no probability or convergence theorem. -/
namespace Terminal
noncomputable section

inductive Here : ℕ → ℝ → Prop where
  | start : Here 0 0
  | plus {n z} : Here n z → Here (n+1) (z+1)
  | minus {n z} : Here n z → Here (n+1) (z-1)

def walk : ℕ → ℝ → (ℝ → ℝ) → ℝ
  | 0, z, g => g z
  | m+1, z, g => (walk m (z+1) g + walk m (z-1) g) / 2

theorem affine (m : ℕ) (z : ℝ) (g h : ℝ → ℝ) (a b : ℝ) :
    walk m z (fun y => a * g y + b * h y) =
      a * walk m z g + b * walk m z h := by
  induction m generalizing z with
  | zero => simp only [walk]
  | succ m ih =>
    simp only [walk, ih]
    ring

theorem monotone (m : ℕ) (n : ℕ) (z : ℝ) (hz : Here n z)
    (g h : ℝ → ℝ) (le : ∀ y, Here (n + m) y → g y ≤ h y) :
    walk m z g ≤ walk m z h := by
  induction m generalizing n z with
  | zero =>
    exact le z hz
  | succ m ih =>
    have l : ∀ y, Here (n + 1 + m) y → g y ≤ h y := by
      rw [show n + 1 + m = n + (m+1) by omega]
      exact le
    simp only [walk]
    linarith [ih (n+1) (z+1) (Here.plus hz) l, ih (n+1) (z-1) (Here.minus hz) l]

def Drift (N : ℕ) (f : ℕ → ℝ → ℝ) : Prop :=
  ∀ n z, n < N → Here n z →
       f (n+1) (z+1) + f (n+1) (z-1) = 2 * (f n z + 1)

theorem backward {N : ℕ} {f : ℕ → ℝ → ℝ} (law : Drift N f)
    (m n : ℕ) (z : ℝ) (hz : Here n z) (eq : n + m = N) :
    walk m z (f N) = f n z + m := by
  induction m generalizing n z with
  | zero =>
    simp only [Nat.add_zero] at eq
    subst n
    simp [walk]
  | succ m ih =>
    have eq' : n+1+m=N := by omega
    rw [walk, ih _ _ (Here.plus hz) eq', ih _ _ (Here.minus hz) eq', Nat.cast_succ]
    linarith [law n z (by omega) hz]

/-- One marked position among m+1 trials. t may be any coefficient. -/
theorem selected (m : ℕ) (z : ℝ) (g : ℝ → ℝ) (t : ℝ) :
    walk (m+1) z (fun y => ((m+1:ℕ) + t * (y - z)) * g y) =
      (↑m+1) * ((1+t)*walk m (z+1) g + (1-t)*walk m (z-1) g) / 2 := by
  induction m generalizing z with
  | zero =>
    simp only [walk, Nat.cast_zero, Nat.cast_add, Nat.cast_one]
    ring
  | succ m ih =>
    have rem (x : ℝ) :
        walk (m+1) x (fun y => ((↑(m+1+1:ℕ):ℝ) + t * (y-z)) * g y) =
        (↑m+1) * ((1+t)*walk m (x+1) g + (1-t)*walk m (x-1) g) / 2 +
        (1+t*(x-z))*walk (m+1) x g := by
      have key : (fun y => ((↑(m+1+1:ℕ):ℝ) + t*(y-z))*g y) =
          (fun y => 1 * (((↑(m+1:ℕ):ℝ) + t*(y-x))*g y) + (1+t*(x-z))*g y) := by
        funext y
        simp only [Nat.cast_succ]
        ring
      rw [key, affine (m+1) x (fun y => ((↑(m+1:ℕ):ℝ) + t*(y-x))*g y) g, ih, one_mul]
    rw [walk, rem, rem]
    simp only [walk, Nat.cast_succ, show z+1-1=z by ring, show z-1+1=z by ring]
    ring

theorem marked (m : ℕ) (z : ℝ) (g : ℝ → ℝ) {c : ℝ} (hc : c=1 ∨ c= -1) :
    walk (m+1) z (fun y => ((↑(m+1:ℕ):ℝ) + c*(y-z))*g y) =
         (↑(m+1:ℕ):ℝ) * walk m (z+c) g := by
  rw [selected]
  rcases hc with h|h
  · rw [h, Nat.cast_succ]
    ring
  · rw [h, ← sub_eq_add_neg z 1, Nat.cast_succ]
    ring

theorem scale (m : ℕ) (z : ℝ) (g : ℝ → ℝ) (a : ℝ) :
    walk m z (fun y => a * g y) = a * walk m z g := by
  simpa only [zero_mul, add_zero] using affine m z g g a 0

theorem normalized (m : ℕ) (z : ℝ) (g : ℝ → ℝ) {c : ℝ} (hc : c=1 ∨ c= -1) :
    walk (m+1) z (fun y => ((↑(m+1:ℕ):ℝ) + c*(y-z))/(↑(m+1:ℕ):ℝ) * g y) =
       walk m (z+c) g := by
  have ne : (↑(m+1:ℕ):ℝ) ≠ 0 := by positivity
  apply (mul_left_cancel₀ ne)
  rw [← scale, ← marked m z g hc]
  congr 1
  funext y
  field_simp

def likelihood : List ℝ → ℝ → ℝ → ℝ
  | [], _, _ => 1
  | c::w, n, y => (n+c*y)/n * likelihood w (n-1) (y-c)

theorem prefix_identity (w : List ℝ) (hw : ∀ i ∈ w, i=1 ∨ i= -1)
    (m : ℕ) (z : ℝ) (g : ℝ → ℝ) :
    walk (m+w.length) z
      (fun y => likelihood w (↑(m+w.length):ℝ) (y-z) * g y) =
    walk m (z+w.sum) g := by
  induction w generalizing z with
  | nil => simp [likelihood]
  | cons c w ih =>
    have hc := hw c (by simp)
    have hw' : ∀ i ∈ w, i=1 ∨ i= -1 :=
      fun i h => hw i (List.mem_cons_of_mem c h)
    let h : ℝ → ℝ := fun y => likelihood w (↑(m+w.length):ℝ) (y-(z+c)) * g y
    have eq : (fun y => likelihood (c::w) (↑(m+(c::w).length):ℝ) (y-z)*g y) =
       fun y => ((↑(m+w.length+1:ℕ):ℝ)+c*(y-z))/(↑(m+w.length+1:ℕ):ℝ) * h y := by
      funext y
      simp only [likelihood, h, List.length_cons, ← Nat.add_assoc, Nat.cast_succ,
        add_sub_cancel_right, sub_add_eq_sub_sub, mul_assoc]
    rw [eq, List.length_cons, ← Nat.add_assoc, normalized _ z h hc, List.sum_cons, ← add_assoc]
    exact ih hw' (z+c)

theorem accessible (w : List ℝ) (hw : ∀ i ∈ w, i=1 ∨ i= -1)
    {n : ℕ} {z : ℝ} (hz : Here n z) : Here (n+w.length) (z+w.sum) := by
  induction w generalizing n z with
  | nil => simpa
  | cons c w ih =>
    have hc := hw c (by simp)
    have hw' : ∀ i ∈ w, i=1 ∨ i= -1 :=
      fun i h => hw i (List.mem_cons_of_mem c h)
    rw [List.length_cons, List.sum_cons, ← add_assoc z c w.sum, show n+(w.length+1) = n+1+w.length by omega]
    rcases hc with h|h
    · rw [h]
      exact ih hw' (Here.plus hz)
    · rw [h, ← sub_eq_add_neg z 1]
      exact ih hw' (Here.minus hz)

theorem terminal {N : ℕ} {f : ℕ → ℝ → ℝ} (law : Drift N f)
    (m : ℕ) (w : List ℝ) (hw : ∀ i ∈ w, i=1 ∨ i= -1) (len : m+w.length=N) :
    walk N 0 (fun y => likelihood w N y * f N y) = f w.length w.sum + m := by
  have reach := accessible w hw Here.start
  simp only [zero_add] at reach
  have eq := prefix_identity w hw m 0 (f N)
  simp only [len, zero_add, sub_zero] at eq
  rw [eq]
  exact backward law m w.length w.sum reach (by omega)

theorem normalization {N : ℕ} {f : ℕ → ℝ → ℝ}
    (law : Drift N f) (initial : f 0 0 = 0) : walk N 0 (f N) = N := by
  simpa only [initial, zero_add] using backward law N 0 0 Here.start (Nat.zero_add _)

theorem mixed_likelihood (n y : ℝ) (hn : 0 < n) (hn' : 1 < n) :
    likelihood [1,-1] n y = (n^2 - y^2)/(n*(n-1)) := by
  have nz : n ≠ 0 := ne_of_gt hn
  have nz' : n-1 ≠ 0 := ne_of_gt (by linarith)
  simp only [likelihood]
  field_simp
  ring

/-- Exact variance budget without normalizing the unbiased terminal law. -/
theorem budget {N : ℕ} {f : ℕ → ℝ → ℝ}
    (law : Drift N f) (initial : f 0 0 = 0) (enough : 2 ≤ N) :
    walk N 0 (fun y => y^2 * f N y) =
      (N:ℝ)^2 - (N:ℝ) * ((N:ℝ)-1) * (f 2 0 - 2) := by
  have hn' : 1 < (N:ℝ) := by exact_mod_cast (show 1 < N by omega)
  have hn : 0 < (N:ℝ) := by linarith
  have ma : (↑(N-2:ℕ):ℝ) = N-2 := by
    rw [Nat.cast_sub enough]
    norm_num
  have pair := terminal law (N-2) [1,-1] (by simp) (by simp; omega)
  simp only [List.length_cons, List.length_nil, List.sum_cons, List.sum_nil, add_zero,
    add_neg_cancel, ma] at pair
  have id : (fun y => y^2 * f N y) =
      fun y => (N:ℝ)^2*f N y + (-((N:ℝ)*((N:ℝ)-1))) *
         (likelihood [1,-1] N y * f N y) := by
    funext y
    rw [mixed_likelihood _ _ hn hn']
    have nz : (N:ℝ) ≠ 0 := ne_of_gt hn
    have nz' : (N:ℝ) - 1 ≠ 0 := ne_of_gt (by linarith)
    field_simp
    ring
  rw [id, affine N 0 (f N) (fun y => likelihood [1,-1] N y * f N y),
    normalization law initial, pair]
  ring

theorem tilted_budget {N : ℕ} {f : ℕ → ℝ → ℝ} (law : Drift N f)
    (initial : f 0 0 = 0) (enough : 2 ≤ N) :
    walk N 0 (fun y => (y / (N:ℝ))^2 * f N y) =
    1 - (f 2 0 - 2) * (1 - 1/(N:ℝ)) := by
  have hN : (0:ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have id : (fun y => (y / (N:ℝ))^2 * f N y) =
      fun y => 1/(N:ℝ)^2 * (y^2 * f N y) := by
    funext y
    ring
  rw [id, scale N 0 (fun y => y^2 * f N y), budget law initial enough]
  field_simp
  ring

end

#print axioms affine
#print axioms monotone
#print axioms backward
#print axioms selected
#print axioms marked
#print axioms scale
#print axioms normalized
#print axioms prefix_identity
#print axioms accessible
#print axioms terminal
#print axioms normalization
#print axioms mixed_likelihood
#print axioms budget
#print axioms tilted_budget

end Terminal
