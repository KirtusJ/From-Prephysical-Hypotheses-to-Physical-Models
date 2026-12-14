import ThreeLabels
/- Arithmetic of the three-ray path, including arbitrary choices of phases.
   Covers non-backtracking paths once their coordinate form has been established.
   Graph construction and the shared coloring protocol are in the text. -/
namespace Routes
noncomputable section
set_option maxHeartbeats 600000

/-- The odd input goes into a mixer with the old spectator (even).
    The ray marked c is about to be bypassed. The new output r will be
    bypassed on the next step, so the path never immediately turns back.
    Norms allow phase changes before and after the operation. -/
inductive RaySteps : ℕ → G → G → G → Prop
  | start {a b c : G} : wt a = 1 → wt b = 0 → wt c = 0 → RaySteps 0 a b c
  | tick {n : ℕ} {a b c u v p q r : G} :
      RaySteps n a b c → wt u = wt a → wt v = wt b →
      wt p = wt ⟨u.a+v.a, u.b+v.b⟩ → wt q = 2 * wt c →
      wt r = wt ⟨u.a-v.a,u.b-v.b⟩ →
      RaySteps (n+1) p q r

theorem odd_wt (a : G) : wt a % 2 = 1 ↔ oddG a := by
  simp only [wt,oddG]
  have A := squareParity a.a
  have B := squareParity a.b
  omega

theorem ray_invariant {k : ℕ} {a b c : G} (h : RaySteps k a b c) :
    wt a % 2 = 1 ∧ wt b % 2 = 0 ∧ (k ≠ 0 → wt c % 2 = 1) ∧
      wt a + wt b + wt c = (2:ℤ)^k := by
  induction h with
  | start ha hb hc => simp [ha,hb,hc]
  | @tick n a b c u v p q r _ hu hv hp hq hr ih =>
    have U : oddG u := (odd_wt u).mp (by rw [hu,ih.1])
    have V : ¬oddG v := mt (odd_wt v).mpr (by rw [hv,ih.2.1]; norm_num)
    have C : wt ⟨u.a+v.a, u.b+v.b⟩ + wt ⟨u.a-v.a,u.b-v.b⟩ =
        2 * wt u + 2 * wt v := by
      simp only [wt]
      ring
    constructor
    · rw [hp, odd_wt]
      simp only [oddG] at *
      omega
    constructor
    · omega
    constructor
    · intro _
      rw [hr, odd_wt]
      simp only [oddG] at *
      omega
    rw [pow_succ]
    linarith only [ih.2.2.2,hu,hv,hp,hq,hr,C]

/-- A positive-length change of frame cannot return to the initial ray or
    end orthogonal to it. The last numerator is odd at the claimed level. -/
theorem ray_no_return {k : ℕ} {a b c : G} (h : RaySteps (k+1) a b c) :
    0 < wt c ∧ wt c < (2:ℤ)^(k+1) ∧ wt c % 2 = 1 := by
  obtain ⟨ha,_,hc,E⟩ := ray_invariant h
  specialize hc (Nat.succ_ne_zero _)
  have x := wt_nonneg a
  have y := wt_nonneg b
  have z := wt_nonneg c
  omega

/-- Given the color of one ray, count color walks of n+1 edges which
    return to it. Each step chooses one of the two other colors. -/
def colorHits : ℕ → ℤ
  | 0 => 0
  | n+1 => 2^(n+1) - colorHits n

theorem colorAlt (k : ℕ) : (colorHits k : ℝ) = 2^(k+1)*alt k := by
  induction k with
  | zero => norm_num [colorHits,alt]
  | succ n ih =>
    rw [colorHits,alt,Int.cast_sub,ih,pow_succ _ (n+1)]
    push_cast
    ring

theorem colorMatches {k : ℕ} {a b c : G} (h : RaySteps k a b c) :
    (colorHits k : ℝ) = 2^(k+1)* qread k (wt c) := by
  rw [colorAlt]
  cases k with
  | zero =>
    cases h with
    | start _ _ hc => norm_num [alt,qread,hc]
  | succ k =>
    have j := (ray_no_return h).2.2
    simp [qread,j]

/-- The odd-to-even step of the two-mixer power used in the memory bound. -/
theorem even_formula (n : ℕ) :
    alt (2*n) = (1 - (1/4:ℝ)^n)/3 := by
  induction n with
  | zero => norm_num [alt]
  | succ n ih =>
    rw [Nat.mul_succ,alt,alt,ih,pow_succ]
    ring

theorem strict_error {n : ℕ} {ε : ℝ} (h : 1 - alt (2*n) ≤ 2*ε) :
    (1:ℝ)/3 < ε := by
  rw [even_formula] at h
  have e : 0 < (1/4:ℝ)^n := by positivity
  linarith

#print axioms ray_invariant
#print axioms ray_no_return
#print axioms colorAlt
#print axioms colorMatches
#print axioms even_formula
#print axioms strict_error
end
end Routes
