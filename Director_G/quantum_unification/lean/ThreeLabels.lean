import GaussMove
import Mathlib.Tactic.IntervalCases

/- A discontinuous response on three labels. The argument works even for
   arbitrary spectator comparisons, at unrelated denominator levels. -/
namespace Routes
noncomputable section
set_option maxHeartbeats 700000

def alt : ℕ → ℝ
  | 0 => 0
  | k+1 => (1-alt k)/2

def qread : ℕ → ℤ → ℝ
  | 0, n => n
  | k+1, n => if n%2=1 then alt (k+1) else qread k (n/2)

theorem alt_bounds (k : ℕ) : 1/4 ≤ alt (k+1) ∧ alt (k+1) ≤ 1/2 := by
  induction k with
  | zero => norm_num [alt]
  | succ n ih =>
    rw [alt]
    constructor <;> linarith [ih.1,ih.2]

theorem qdouble (k : ℕ) (n : ℤ) : qread (k+1) (2*n) = qread k n := by
  rw [qread, if_neg (by omega), show 2*n/2=n by omega]

theorem qscale (k d : ℕ) (n : ℤ) : qread (k+d) (2^d*n) = qread k n := by
  induction d with
  | zero => simp
  | succ t ih =>
    rw [Nat.add_succ,pow_succ',mul_assoc,qdouble,ih]

theorem same_mass {k l : ℕ} {n m : ℤ} (e : 2^l*n = 2^k*m) : qread k n = qread l m := by
  calc qread k n = qread (k+l) (2^l*n) := (qscale k l n).symm
       _ = qread (l+k) (2^k*m) := by rw [e,Nat.add_comm k l]
       _ = _ := qscale l k m

theorem qzero (k : ℕ) : qread k 0 = 0 := by induction k <;> simp_all [qread]

theorem qpos (k : ℕ) {n : ℤ} (hn : 0 < n) : 0 < qread k n := by
  induction k generalizing n with
  | zero => simpa [qread] using hn
  | succ t ih =>
    rw [qread]
    split
    · linarith [(alt_bounds t).1]
    · exact ih (by omega)

theorem qbasis (k : ℕ) : qread k (2^k) = 1 := by
  simpa [qread] using qscale 0 k 1

theorem mod_four (z : G) : wt z % 4 ≤ 2 := by
  have A := squareParity z.a
  have B := squareParity z.b
  unfold wt
  omega

theorem q_unit {a b c : ℤ} (h : a+b+c = 2)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    qread 1 a + qread 1 b + qread 1 c = 1 := by
  have half : ∀ d : ℤ, 0 ≤ d → d ≤ 2 → qread 1 d = d / (2 : ℝ) := by
    intro d hd hd'
    interval_cases d <;> norm_num [qread,alt]
  rw [half a ha (by omega), half b hb (by omega),half c hc (by omega)]
  have s : (a:ℝ)+b+c=2 := by exact_mod_cast h
  linarith

theorem q_case {a b c : ℤ} {k : ℕ}
    (ha : a%4=1) (hb : b%4=1) (hc : c%4=2) :
    qread (k+2) a + qread (k+2) b + qread (k+2) c = 1 := by
  have e : ∀ d : ℤ, d%4=1 → qread (k+2) d = alt (k+2) := by
    intro d hd
    rw [qread,if_pos (by omega)]
  have f : qread (k+2) c = alt (k+1) := by
    rw [qread,if_neg (by omega),qread,if_pos (by omega)]
  rw [e a ha, e b hb, f, alt]
  ring

theorem three_labels {k : ℕ} (x y z : G) (h : wt x + wt y + wt z = 2^k) :
    qread k (wt x) + qread k (wt y) + qread k (wt z) = 1 := by
  induction k generalizing x y z with
  | zero =>
    rw [pow_zero] at h
    simp only [qread]
    exact_mod_cast h
  | succ k ih =>
    cases k with
    | zero =>
      rw [pow_one] at h
      exact q_unit h (wt_nonneg x) (wt_nonneg y) (wt_nonneg z)
    | succ k =>
      have A := mod_four x
      have B := mod_four y
      have C := mod_four z
      rw [pow_succ, pow_succ] at h
      by_cases S : wt x % 2 = 0 ∧ wt y % 2 = 0 ∧ wt z % 2 = 0
      · have even : ∀ u : G, wt u % 2 = 0 → wt u = 2 * wt (divG u) := by
          intro u hu
          have H := (parity u).1
          exact (congrArg wt (descend (z:=u) (by intro ha; have h1 := H.mpr ha; omega))).symm.trans (lift_wt _)
        have X := even x S.1
        have Y := even y S.2.1
        have Z := even z S.2.2
        rw [X,Y,Z,qdouble,qdouble,qdouble]
        exact ih _ _ _ (by rw [pow_succ]; omega)
      have F : (wt x % 4=1 ∧ wt y % 4=1 ∧ wt z % 4=2) ∨
               (wt x % 4=1 ∧ wt z % 4=1 ∧ wt y % 4=2) ∨
               (wt y % 4=1 ∧ wt z % 4=1 ∧ wt x % 4=2) := by omega
      rcases F with ⟨a,b,c⟩|⟨a,c,b⟩|⟨b,c,a⟩
      · exact q_case a b c
      · linarith only [q_case (k:=k) a c b]
      · linarith only [q_case (k:=k) b c a]

theorem separated :
    wt ⟨2,1⟩ + wt ⟨1,0⟩ + wt ⟨1,1⟩ = 2^3 ∧
    qread 3 (wt ⟨2,1⟩) = 3/8 ∧ qread 3 (wt ⟨1,0⟩) = 3/8 ∧
    qread 3 (wt ⟨1,1⟩) = 1/4 ∧
    (wt ⟨2,1⟩ : ℝ) / 2^3 - qread 3 (wt ⟨2,1⟩) = 1/4 := by
  norm_num [qread,wt,alt]

#print axioms same_mass
#print axioms qzero
#print axioms qpos
#print axioms qbasis
#print axioms three_labels
#print axioms separated
end
end Routes
