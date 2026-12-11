import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open scoped BigOperators
namespace RecordBound
-- x is the correctly labelled branch norm, u are incorrect branch norms.
theorem row_tangent {m : ℕ} (x a b : ℝ) (u : Fin m → ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    a*b*(x + ∑ i, u i)^2 ≤ (a+m*b)*(b*x^2+a*∑ i, (u i)^2) := by
  have cs := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun _ : Fin m => (1:ℝ)) u
  simp at cs
  have h := Finset.sum_nonneg (s := Finset.univ)
    (fun (i : Fin m) (_ : i ∈ Finset.univ) => sq_nonneg (a*u i-b*x))
  have exp (i : Fin m) : (a*u i-b*x)^2 = a^2*(u i)^2-(2*a*b*x)*u i+(b*x)^2 := by ring
  simp only [exp,Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,
    Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul] at h
  nlinarith [mul_nonneg (mul_nonneg ha hb) (sub_nonneg.mpr cs)]
-- Summing across all outcomes retains every success/failure branch.
theorem sum_tangent {m k : ℕ} (x : Fin k → ℝ) (u : Fin k → Fin m → ℝ)
    (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    a*b*(∑ y, (x y + ∑ j, u y j)^2) ≤
      (a+m*b)*(b*(∑ y, (x y)^2)+a*∑ y, ∑ j, (u y j)^2) := by
  have h := Finset.sum_le_sum (s := (Finset.univ : Finset (Fin k)))
    (fun y _ => row_tangent (x y) a b (u y) ha hb)
  simpa only [Finset.mul_sum, Finset.sum_add_distrib,mul_add] using h
-- Normalized symmetric seed: a is the diagonal amplitude, b every off-diagonal amplitude.
theorem symmetric_seed {m : ℕ} (a b : ℝ) (norm : a^2 + m*b^2 = 1) :
    (1-a^2) = m*b^2 ∧
    a*b*(a+m*b)^2 = (a+m*b)*(b*a^2+a*(m*b^2)) := by
  constructor
  · linarith
  · ring
theorem root_boundary {m : ℕ} (hm : 0 < m) (G : ℝ) (hG : 0 ≤ G) (hle : G ≤ 1) :
    let a := Real.sqrt G
    let b := Real.sqrt ((1-G)/m)
    a^2 + m*b^2 = 1 ∧
      a + m*b = Real.sqrt G + Real.sqrt ((m:ℝ)*(1-G)) := by
  have hm' : (0:ℝ) < m := by exact_mod_cast hm
  have hg0 : 0 ≤ 1-G := sub_nonneg.mpr hle
  have hq : 0 ≤ (1-G)/(m:ℝ) := div_nonneg hg0 hm'.le
  have cancel : (m:ℝ) * ((1-G)/m) = 1-G := by
    calc _ = ((1-G)/m)*m := mul_comm _ _
         _ = 1-G := div_mul_cancel₀ _ hm'.ne'
  have hh := Real.sq_sqrt hq
  dsimp
  constructor
  · rw [Real.sq_sqrt hG,hh]
    rw [cancel]
    ring
  · congr 1
    symm
    apply (Real.sqrt_eq_iff_eq_sq (mul_nonneg hm'.le hg0) (mul_nonneg hm'.le (Real.sqrt_nonneg _))).mpr
    rw [mul_pow, hh]
    nlinarith [congrArg (fun z : ℝ => (m:ℝ)*z) cancel]
end RecordBound

namespace RecordBound
theorem interior_frontier (m : ℕ) (hm : 0<m) (F G : ℝ) (h0 : 0<G) (h1 : G<1)
    (family : ∀ a b : ℝ, 0≤a → 0≤b →
      a*b*((m+1:ℝ)*F) ≤ (a+m*b)*(b*G+a*(1-G))) :
    (m+1:ℝ)*F ≤ (Real.sqrt G+Real.sqrt ((m:ℝ)*(1-G)))^2 := by
  let a := Real.sqrt G
  let b := Real.sqrt ((1-G)/(m:ℝ))
  have hm' : (0:ℝ)<m := by exact_mod_cast hm
  have ha : 0<a := Real.sqrt_pos.mpr h0
  have hb : 0<b := Real.sqrt_pos.mpr (div_pos (sub_pos.mpr h1) hm')
  have h := family a b ha.le hb.le
  obtain ⟨hn,he⟩ := root_boundary hm G h0.le h1.le
  change a^2+m*b^2=1 at hn
  change a+m*b=_ at he
  have ga : a^2=G := Real.sq_sqrt h0.le
  have e : (a+m*b)*(b*G+a*(1-G))=a*b*(a+m*b)^2 := by
    rw [←ga, (symmetric_seed a b hn).1]
    exact (symmetric_seed a b hn).2.symm
  rw [e] at h
  rw [←he]
  exact le_of_mul_le_mul_left h (mul_pos ha hb)
theorem seed_guess_optimal (m : ℕ) (a b G' : ℝ) (hgap : b<a) (hk : 0<a+m*b)
    (hn : a^2 + m*b^2 = 1)
    (h : a*b*(a+m*b)^2 ≤ (a+m*b)*(b*G'+a*(1-G'))) : G' ≤ a^2 := by
  rw [(symmetric_seed a b hn).2] at h
  have h' := le_of_mul_le_mul_left h hk
  have e : m*b^2=1-a^2 := by linarith
  rw [e] at h'
  by_contra hc
  have := mul_pos (sub_pos.mpr hgap) (sub_pos.mpr (lt_of_not_ge hc))
  nlinarith
#print axioms interior_frontier
#print axioms seed_guess_optimal
end RecordBound
