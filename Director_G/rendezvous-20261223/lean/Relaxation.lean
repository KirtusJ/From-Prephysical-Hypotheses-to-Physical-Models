import Mathlib.Analysis.Calculus.LocalExtr.Rolle
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic.Ring

/- The continuous zero count. A chain of length n successively removes n
   real first-order factors. No distinctness of the factors is assumed. -/
namespace Relaxation

inductive Chain : ℕ → (ℝ → ℝ) → Prop where
  | nil {f} (h : ∀ t, f t = 0) : Chain 0 f
  | step {n : ℕ} {f g : ℝ → ℝ} (r : ℝ)
      (h : ∀ t, HasDerivAt f (g t + r * f t) t)
      (tail : Chain n g) : Chain (n+1) f

theorem rigid {n : ℕ} {f : ℝ → ℝ} (h : Chain n f)
    (x : Fin n → ℝ) (hm : StrictMono x) (hz : ∀ i, f (x i) = 0) :
    ∀ t, f t = 0 := by
  induction h with
  | nil h => exact h
  | @step n f g r h _ ih =>
    let w : ℝ → ℝ := fun t => Real.exp (-r*t)
    let F : ℝ → ℝ := fun t => w t * f t
    have hw (t : ℝ) : w t ≠ 0 := Real.exp_ne_zero _
    have hd (t : ℝ) : HasDerivAt F (w t * g t) t := by
      have he := (((hasDerivAt_id' t).const_mul (-r)).exp).mul (h t)
      convert he using 1
      unfold w
      ring
    have hc : Continuous F := continuous_iff_continuousAt.mpr fun t => (hd t).continuousAt
    have hf (i) : F (x i) = 0 := by simp [F, hz]
    have br (i : Fin n) : ∃ y, (x i.castSucc < y ∧ y < x i.succ) ∧ g y = 0 := by
      obtain ⟨y, hy, hzero⟩ := exists_hasDerivAt_eq_zero
        (f' := fun t => w t * g t) (hm (Fin.castSucc_lt_succ i))
        hc.continuousOn ((hf _).trans (hf _).symm) (fun z _ => hd z)
      exact ⟨y, hy, (mul_eq_zero.mp hzero).resolve_left (hw y)⟩
    choose y hy hzero using br
    have hmy : StrictMono y := by
      intro i j hij
      have hj : i.succ ≤ j.castSucc := hij
      exact ((hy i).2.trans_le (hm.monotone hj)).trans (hy j).1
    have hg := ih y hmy hzero
    have hconst := is_const_of_deriv_eq_zero (f := F)
      (fun t => (hd t).differentiableAt)
      (fun t => by rw [(hd t).deriv, hg t, mul_zero])
    intro t
    exact (mul_eq_zero.mp ((hconst t (x 0)).trans (hf 0))).resolve_left (hw t)

#print axioms rigid

/- A triangular system. Each successive function has derivative equal
   to a constant times itself plus a combination of the later functions. -/
abbrev Curve := ℝ → ℝ

inductive Comb : List Curve → Curve → Prop where
  | nil : Comb [] (fun _ => 0)
  | cons {ys y f} (c : ℝ) (h : Comb ys f) :
      Comb (y :: ys) (fun t => c * y t + f t)

inductive Tri : List Curve → Prop where
  | nil : Tri []
  | cons {ys y g} (r : ℝ) (tail : Tri ys) (hg : Comb ys g)
      (hy : ∀ t, HasDerivAt y (g t + r * y t) t) : Tri (y :: ys)

theorem combine {ys f g} (hf : Comb ys f) (hg : Comb ys g) (a : ℝ) :
    Comb ys (fun t => a * f t + g t) := by
  induction hf generalizing g with
  | nil =>
    cases hg
    simp only [mul_zero, add_zero]
    exact .nil
  | @cons ys y f c _ ih =>
    cases hg with
    | cons b h =>
      convert Comb.cons (y := y) (a*c + b) (ih h) using 1
      funext t
      ring

theorem shift {ys} (sys : Tri ys) (r : ℝ) {f} (hf : Comb ys f) :
    ∃ g, Comb ys g ∧ ∀ t, HasDerivAt f (g t + r * f t) t := by
  induction sys generalizing f with
  | nil =>
    cases hf
    exact ⟨_, .nil, fun t => by simpa using (hasDerivAt_const t (0 : ℝ))⟩
  | @cons ys y g s _ hg hy ih =>
    cases hf with
    | cons c hu =>
      obtain ⟨k, hk, hd⟩ := ih hu
      refine ⟨_, .cons (c*(s-r)) (combine hg hk c), fun t => ?_⟩
      convert ((hy t).const_mul c).add (hd t) using 1
      ring

theorem annihilate {ys} (sys : Tri ys) {f} (hf : Comb ys f) : Chain ys.length f := by
  induction sys generalizing f with
  | nil =>
    cases hf
    exact .nil (fun _ => rfl)
  | @cons ys y g r tail hg hy ih =>
    cases hf with
    | cons c hu =>
      obtain ⟨k, hk, hd⟩ := shift tail r hu
      refine Chain.step r ?_ (ih (combine hg hk c))
      intro t
      convert ((hy t).const_mul c).add (hd t) using 1
      ring

theorem triangular_zero {ys} (sys : Tri ys) {f} (hf : Comb ys f)
    (x : Fin ys.length → ℝ) (hm : StrictMono x) (hz : ∀ i, f (x i) = 0) :
    ∀ t, f t = 0 :=
  rigid (annihilate sys hf) x hm hz

#print axioms triangular_zero

/-- For two trajectories of the same real upper triangular system, six
distinct ties of the squared Euclidean norms force a tie at every time. -/
theorem six_ties {a b c p q r : ℝ} {x1 x2 x3 y1 y2 y3 : Curve}
    (hx1 : ∀ t, HasDerivAt x1 (a*x1 t + p*x2 t + q*x3 t) t)
    (hx2 : ∀ t, HasDerivAt x2 (b*x2 t + r*x3 t) t)
    (hx3 : ∀ t, HasDerivAt x3 (c*x3 t) t)
    (hy1 : ∀ t, HasDerivAt y1 (a*y1 t + p*y2 t + q*y3 t) t)
    (hy2 : ∀ t, HasDerivAt y2 (b*y2 t + r*y3 t) t)
    (hy3 : ∀ t, HasDerivAt y3 (c*y3 t) t)
    (times : Fin 6 → ℝ) (hm : StrictMono times)
    (hz : ∀ i, x1 (times i)^2 + x2 (times i)^2 + x3 (times i)^2 =
                 y1 (times i)^2 + y2 (times i)^2 + y3 (times i)^2) :
    ∀ t, x1 t^2 + x2 t^2 + x3 t^2 = y1 t^2 + y2 t^2 + y3 t^2 := by
  let z11 : Curve := fun t => x1 t * x1 t - y1 t * y1 t
  let z12 : Curve := fun t => x1 t * x2 t - y1 t * y2 t
  let z13 : Curve := fun t => x1 t * x3 t - y1 t * y3 t
  let z22 : Curve := fun t => x2 t * x2 t - y2 t * y2 t
  let z23 : Curve := fun t => x2 t * x3 t - y2 t * y3 t
  let z33 : Curve := fun t => x3 t * x3 t - y3 t * y3 t
  have sys5 : Tri [z33] := by
    refine Tri.cons (2*c) Tri.nil Comb.nil ?_
    intro t
    convert ((hx3 t).mul (hx3 t)).sub ((hy3 t).mul (hy3 t)) using 1
    dsimp only [z33]
    ring
  have sys4 : Tri [z23, z33] := by
    refine Tri.cons (b+c) sys5 (Comb.cons (r) Comb.nil) ?_
    intro t
    convert ((hx2 t).mul (hx3 t)).sub ((hy2 t).mul (hy3 t)) using 1
    dsimp only [z23, z33]
    ring
  have sys3 : Tri [z22, z23, z33] := by
    refine Tri.cons (2*b) sys4 (Comb.cons (2*r) (Comb.cons (0) Comb.nil)) ?_
    intro t
    convert ((hx2 t).mul (hx2 t)).sub ((hy2 t).mul (hy2 t)) using 1
    dsimp only [z22, z23, z33]
    ring
  have sys2 : Tri [z13, z22, z23, z33] := by
    refine Tri.cons (a+c) sys3 (Comb.cons (0) (Comb.cons (p) (Comb.cons (q) Comb.nil))) ?_
    intro t
    convert ((hx1 t).mul (hx3 t)).sub ((hy1 t).mul (hy3 t)) using 1
    dsimp only [z13, z22, z23, z33]
    ring
  have sys1 : Tri [z12, z13, z22, z23, z33] := by
    refine Tri.cons (a+b) sys2 (Comb.cons (r) (Comb.cons (p) (Comb.cons (q) (Comb.cons (0) Comb.nil)))) ?_
    intro t
    convert ((hx1 t).mul (hx2 t)).sub ((hy1 t).mul (hy2 t)) using 1
    dsimp only [z12, z13, z22, z23, z33]
    ring
  have sys0 : Tri [z11, z12, z13, z22, z23, z33] := by
    refine Tri.cons (2*a) sys1 (Comb.cons (2*p) (Comb.cons (2*q) (Comb.cons (0) (Comb.cons (0) (Comb.cons (0) Comb.nil))))) ?_
    intro t
    convert ((hx1 t).mul (hx1 t)).sub ((hy1 t).mul (hy1 t)) using 1
    dsimp only [z11, z12, z13, z22, z23, z33]
    ring
  let d : Curve := fun t =>
    x1 t^2 + x2 t^2 + x3 t^2 - (y1 t^2 + y2 t^2 + y3 t^2)
  have hc : Comb [z11,z12,z13,z22,z23,z33] d := by
    convert (show Comb [z11,z12,z13,z22,z23,z33] (fun t => 1*z11 t + (0*z12 t + (0*z13 t + (1*z22 t + (0*z23 t + (1*z33 t + 0)))))) from (Comb.cons (1) (Comb.cons (0) (Comb.cons (0) (Comb.cons (1) (Comb.cons (0) (Comb.cons (1) Comb.nil))))))) using 1
    funext t
    dsimp only [d,z11,z12,z13,z22,z23,z33]
    ring
  intro t
  exact sub_eq_zero.mp (triangular_zero sys0 hc times hm (fun i => sub_eq_zero.mpr (hz i)) t)

#print axioms six_ties

end Relaxation
