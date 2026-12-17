import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/- A positivity certificate for the compensated Hessian, proved at the
   level of an arbitrary commutative monoid. No measure theory, regularity
   or asymptotic growth assumption. The second step removing the
   compensation and representing f by moments is a separate argument. -/
namespace Shifted
noncomputable section

variable {ι A : Type} [Fintype ι] [AddCommMonoid A]

def mean (p : ι → ℝ) (h : ι → ℝ) : ℝ := ∑ i, p i * h i

theorem ma (p a b : ι → ℝ) :
    mean p (fun i => a i+b i) = mean p a + mean p b := by
  simp only [mean, mul_add, Finset.sum_add_distrib]

theorem mc (p : ι → ℝ) (c : ℝ) :
    mean p (fun _ => c) = (∑ i, p i)*c := by
  simp only [mean, Finset.sum_mul]

theorem ml (p : ι → ℝ) (c : ℝ) (g : ι → ℝ) :
    mean p (fun i => c*g i) = c * mean p g := by
  simp only [mean, Finset.mul_sum]
  exact Finset.sum_congr rfl (fun i _ => by ring)

theorem mm (p a : ι → ℝ) (g : ι → ι → ℝ) :
    mean p (fun i => mean a (fun j => g i j)) =
    mean a (fun j => mean p (fun i => g i j)) := by
  simp only [mean, Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl (fun j _ => Finset.sum_congr rfl (fun i _ => by ring))

theorem mpos (p g : ι → ℝ) (hp : ∀ i, 0 ≤ p i) (hg : ∀ i, 0 ≤ g i) :
    0 ≤ mean p g :=
  Finset.sum_nonneg (fun i _ => mul_nonneg (hp i) (hg i))

def op (z : ι → A) (p a : ι → ℝ) (f : A → ℝ) (x : A) : ℝ :=
  mean p (fun i => a i * f (x+z i))

def drift (z : ι → A) (p : ι → ℝ) (f : A → ℝ) (c : ℝ) :=
  ∀ x : A, mean p (fun i => f (x+z i)) = f x + c

variable {z : ι → A} {p : ι → ℝ} {f : A → ℝ} {c : ℝ}

theorem op_drift (hd : drift z p f c) (a : ι → ℝ) :
    drift z p (op z p a f) (c * mean p a) := by
  intro x
  unfold op
  rw [mm]
  simp_rw [ml p (a _)]
  simp_rw [show ∀ i j, x + z i + z j = x + z j + z i from
    fun i j => add_right_comm x (z i) (z j)]
  simp_rw [hd _]
  simp only [mul_add,ma]
  congr 1
  conv_rhs => rw [← ml]
  exact congrArg (mean p) (funext fun i => mul_comm _ _)

def expr (z : ι → A) (p a : ι → ℝ) (f : A → ℝ) (c : ℝ)
    (n t : ℝ) (x : A) : ℝ :=
  t^2 * (f x + n*c) +
  2*t*n * op z p a f x +
  n * op z p (fun i => a i ^ 2) f x +
  n*(n-1) * (op z p a (op z p a f) x + c * mean p (fun i => a i ^ 2))

/-- Exact finite recursion for an arbitrary starting offset t. -/
theorem expr_step (hd : drift z p f c) (hp : ∑ i, p i = 1)
    {a : ι → ℝ} (ha : mean p a = 0) (n t : ℝ) (x : A) :
    mean p (fun i => expr z p a f c n (t+a i) (x+z i)) =
      expr z p a f c (n+1) t x := by
  let g := op z p a f
  let b := fun i => a i ^ 2
  let u := op z p b f
  let v := op z p a g
  have hg : drift z p g 0 := by simpa only [ha,mul_zero,g] using op_drift hd a
  have hv : drift z p v 0 := by simpa only [zero_mul,v] using op_drift hg a
  have hu : drift z p u (c * mean p b) := op_drift hd b
  have eq : (fun i => expr z p a f c n (t+a i) (x+z i)) =
      fun i =>
        t^2 * f (x+z i) + (2*t)*(a i * f (x+z i)) + b i * f (x+z i) +
        t^2*n*c + (2*t*n*c)*a i + (n*c)*b i +
        (2*t*n)*g (x+z i) + (2*n)*(a i * g (x+z i)) +
        n*u (x+z i) + (n*(n-1))*v (x+z i) +
        n*(n-1)*c*mean p b := by
    funext i
    simp only [expr, g, b, u, v]
    ring
  rw [eq]
  simp only [ma]
  rw [ml p (t^2), ml p (2*t), mc, ml p (2*t*n*c), ml p (n*c),
      ml p (2*t*n), ml p (2*n), ml p n, ml p (n*(n-1)), mc]
  rw [hd x, hg x, hu x, hv x, hp, ha]
  unfold expr
  change t^2 * (f x+c) + (2*t)*g x + u x + _ + _ + _ + _ + (2*n)*v x + _ + _ + _ = _
  dsimp only [v,u,g,b]
  ring

theorem expr_nonneg (hd : drift z p f c) (hp : ∑ i, p i = 1)
    {a : ι → ℝ} (ha : mean p a = 0) (hpos : ∀ i, 0 ≤ p i)
    (hf : ∀ x, 0 ≤ f x) (n : ℕ) (t : ℝ) (x : A) :
    0 ≤ expr z p a f c n t x := by
  induction n generalizing t x with
  | zero =>
    simpa [expr] using mul_nonneg (sq_nonneg t) (hf x)
  | succ n ih =>
    rw [Nat.cast_succ, ← expr_step hd hp ha]
    exact mpos p _ hpos (fun i => ih _ _)

/-- A degree-two polynomial nonnegative at every positive integer
has a nonnegative leading coefficient. -/
theorem leading {u v : ℝ}
    (h : ∀ n : ℕ, 0 ≤ (n:ℝ)*u + (n:ℝ)*(n-1)*v) : 0 ≤ v := by
  by_contra! hv
  have hn := neg_pos.mpr hv
  obtain ⟨m, hm⟩ := exists_nat_gt (u/(-v))
  have hm' := (div_lt_iff₀ hn).mp hm
  have h1 := h (m+1)
  rw [Nat.cast_add, Nat.cast_one] at h1
  have h2 : 0 < (m:ℝ)+1 := by positivity
  have h3 : u+(m:ℝ)*v < 0 := by linarith
  linarith only [h1, mul_neg_of_pos_of_neg h2 h3]

/-- For centered scores a, apply this with aᵢ=(wᵢ/pᵢ)−∑ wⱼ.
The first term then equals wᵀH_f w and the second equals
C·wᵀ(diag(1/p)−11ᵀ)w. -/
theorem shifted_bound (hd : drift z p f c) (hp : ∑ i, p i = 1)
    {a : ι → ℝ} (ha : mean p a = 0) (hpos : ∀ i, 0 ≤ p i)
    (hf : ∀ x, 0 ≤ f x) (x : A) :
    0 ≤ op z p a (op z p a f) x + c * mean p (fun i => a i ^ 2) := by
  apply leading (u := op z p (fun i => a i ^ 2) f x)
  intro n
  simpa only [expr, zero_pow (by decide : 2 ≠ 0),zero_mul,mul_zero,zero_add]
    using expr_nonneg hd hp ha hpos hf n 0 x


def diff (z : ι → A) (w : ι → ℝ) (f : A → ℝ) (x : A) : ℝ :=
  mean w (fun i => f (x+z i)) - (∑ i, w i)*f x

def centered (p w : ι → ℝ) (i : ι) : ℝ := w i / p i - ∑ j, w j

theorem cen_mean (hp : ∑ i, p i = 1) (hpos : ∀ i, 0 < p i)
    (w : ι → ℝ) : mean p (centered p w) = 0 := by
  have h1 : (fun i => p i * centered p w i) = fun i => w i - p i*(∑ j, w j) := by
    funext i
    simp only [centered,mul_sub,mul_div_cancel₀ _ (hpos i).ne']
  unfold mean
  rw [h1, Finset.sum_sub_distrib, ← Finset.sum_mul, hp, one_mul, sub_self]

theorem cen_op (hd : drift z p f c) (hpos : ∀ i, 0 < p i)
    (w : ι → ℝ) (x : A) :
    op z p (centered p w) f x = diff z w f x - (∑ i, w i)*c := by
  have h1 : op z p (centered p w) f x =
      mean w (fun i => f (x+z i)) - (∑ i, w i)*mean p (fun i => f (x+z i)) := by
    simp only [mean,op, Finset.mul_sum, ← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro i _
    have hn : p i ≠ 0 := (hpos i).ne'
    unfold centered
    field_simp
    ring
  rw [h1,hd x,diff]
  ring

theorem diff_offset (k : ℝ) (w : ι → ℝ) (x : A) :
    diff z w (fun y => f y - k) x = diff z w f x := by
  simp only [diff,mean,mul_sub,Finset.sum_sub_distrib,← Finset.sum_mul]
  ring

theorem cen_twice (hd : drift z p f c) (hp : ∑ i, p i = 1)
    (hpos : ∀ i, 0 < p i) (w : ι → ℝ) (x : A) :
    op z p (centered p w) (op z p (centered p w) f) x =
      diff z w (diff z w f) x := by
  have hgo := op_drift hd (centered p w)
  rw [cen_mean hp hpos, mul_zero] at hgo
  have e : op z p (centered p w) f =
          fun y => diff z w f y - (∑ i, w i)*c := funext (cen_op hd hpos w)
  rw [cen_op hgo hpos, mul_zero, sub_zero, e, diff_offset]

theorem cen_variance (hp : ∑ i, p i = 1) (hpos : ∀ i, 0 < p i) (w : ι → ℝ) :
    mean p (fun i => centered p w i ^ 2) = (∑ i, w i ^ 2 / p i) - (∑ i, w i)^2 := by
  have h1 : (fun i => p i * centered p w i ^ 2) =
            fun i => w i ^ 2 / p i - (2*∑ j,w j)*w i + (∑ j,w j)^2*p i := by
    funext i
    have hn : p i ≠ 0 := (hpos i).ne'
    unfold centered
    field_simp
    ring
  unfold mean
  rw [h1, Finset.sum_add_distrib, Finset.sum_sub_distrib,
      ← Finset.mul_sum, ← Finset.mul_sum, hp]
  ring

/-- Full finite-direction inequality for the Hessian at each point.
No return or second step is needed. -/
theorem compensated_hessian (hd : drift z p f c) (hp : ∑ i, p i = 1)
    (hpos : ∀ i, 0 < p i) (hf : ∀ x, 0 ≤ f x) (w : ι → ℝ) (x : A) :
    0 ≤ diff z w (diff z w f) x + c * ((∑ i, w i ^ 2 / p i) - (∑ i, w i)^2) := by
  rw [← cen_twice hd hp hpos, ← cen_variance hp hpos]
  exact shifted_bound hd hp (cen_mean hp hpos w) (fun i => (hpos i).le) hf x

end

#print axioms ma
#print axioms mc
#print axioms ml
#print axioms mm
#print axioms mpos
#print axioms op_drift
#print axioms expr_step
#print axioms expr_nonneg
#print axioms leading
#print axioms shifted_bound
#print axioms cen_mean
#print axioms cen_op
#print axioms diff_offset
#print axioms cen_twice
#print axioms cen_variance
#print axioms compensated_hessian

end Shifted
