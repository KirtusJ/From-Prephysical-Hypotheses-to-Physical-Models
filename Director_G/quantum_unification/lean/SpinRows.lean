import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
open Matrix
open scoped ComplexOrder

/- A necessary Fourier support condition from positivity of the filtered
partial transpose. Rows and columns are pairs of charge labels in a box.
z n is exp(i*pi*n/m). The argument only needs the short-arc conditions. -/
namespace SpinRows
noncomputable section

theorem same {ι : Type} [Fintype ι] {A : Matrix ι ι ℂ} (h : A.PosSemidef)
    (i j k : ι) (ha : A i i = A i j) (hb : A j i = A j j) :
    A k i = A k j := by
  classical
  let x : ι → ℂ := Pi.single i 1 - Pi.single j 1
  have hx : star x ⬝ᵥ A *ᵥ x = 0 := by
    simp only [x,star_sub, ← Pi.single_star, star_one, mulVec_sub, mulVec_single_one,
      sub_dotProduct, single_dotProduct, Pi.sub_apply, transpose_apply]
    rw [ha,hb]
    ring
  have hx' := (h.dotProduct_mulVec_zero_iff x).mp hx
  exact sub_eq_zero.mp (by
    simpa only [x, mulVec_sub, mulVec_single_one, Pi.sub_apply, transpose_apply,
      Pi.zero_apply] using congrFun hx' k)

abbrev Side (m : ℕ) := Fin (m+1)
abbrev Pair (m : ℕ) := Side m × Side m
abbrev Point (m : ℕ) := Pair m × Pair m
variable {m : ℕ}

def delta (a b : Pair m) : ℤ :=
  (a.1.val : ℤ) - a.2.val - ((b.1.val : ℤ) - b.2.val)
def plus (a b : Pair m) : ℤ := (a.1.val : ℤ) + b.2.val - m
def phase (x y : Point m) := plus x.1 y.1 * plus x.2 y.2 - plus y.1 x.1 * plus y.2 x.2
def kernel (m : ℕ) (z : ℤ → ℂ) (f : ℤ → ℤ → ℂ) : Matrix (Point m) (Point m) ℂ :=
  Matrix.of fun x y => z (phase x y) * f (delta x.1 y.1) (delta x.2 y.2)

theorem split (hm : 0 < m) (d : ℤ) (hd : |d| < 2*(m:ℤ)) :
    ∃ a b c : Pair m, delta a b = d ∧
      (c.1.val : ℤ) = (b.1.val : ℤ)+1 ∧ (c.2.val : ℤ) = (b.2.val : ℤ)+1 := by
  rw [abs_lt] at hd
  let i := (max d 0 : ℤ).toNat
  let j := (max (-d) 0 : ℤ).toNat
  refine ⟨(⟨min i m, by omega⟩,⟨min j m, by omega⟩),
    (⟨j-m, by omega⟩,⟨i-m, by omega⟩),
    (⟨j-m+1, by omega⟩,⟨i-m+1, by omega⟩),?_,?_,?_⟩ <;> simp only [delta] <;> omega

theorem flat {z : ℤ → ℂ} {f : ℤ → ℤ → ℂ} (x y : Point m)
    (h : delta x.1 y.1 = 0) (k : delta x.2 y.2 = 0) :
    kernel m z f x y = z 0 * f 0 0 := by
  have h1 : plus x.1 y.1 = plus y.1 x.1 := by unfold plus; unfold delta at h; omega
  have h2 : plus x.2 y.2 = plus y.2 x.2 := by unfold plus; unfold delta at k; omega
  simp only [kernel, Matrix.of_apply, h,k, phase,h1,h2,sub_self]

theorem obstruction {z : ℤ → ℂ} {f : ℤ → ℤ → ℂ}
    (ps : (kernel m z f).PosSemidef) (nz : ∀ n, z n ≠ 0)
    (mul : ∀ a b, z (a+b) = z a * z b)
    (x y w : Point m) (h : delta y.1 w.1 = 0) (k : delta y.2 w.2 = 0)
    (d : ℤ) (hph : phase x w = phase x y + d) (hd : z d ≠ 1) :
    f (delta x.1 y.1) (delta x.2 y.2) = 0 := by
  have h0 : delta w.1 y.1 = 0 := by unfold delta at *; omega
  have k0 : delta w.2 y.2 = 0 := by unfold delta at *; omega
  have hh := same ps y w x
    (by rw [flat y w h k,flat y y (by simp [delta]) (by simp [delta])])
    (by rw [flat w y h0 k0,flat w w (by simp [delta]) (by simp [delta])])
  have h1 : delta x.1 w.1 = delta x.1 y.1 := by unfold delta at *; omega
  have h2 : delta x.2 w.2 = delta x.2 y.2 := by unfold delta at *; omega
  simp only [kernel, Matrix.of_apply,hph,mul,h1,h2,mul_assoc] at hh
  have eq := mul_left_cancel₀ (nz _) hh
  by_contra he
  exact hd (mul_right_cancel₀ he (eq.symm.trans (one_mul _).symm))

/-- All nonconstant Fourier coefficients in this open box vanish. -/
theorem openBox {z : ℤ → ℂ} {f : ℤ → ℤ → ℂ} (hm : 0 < m)
    (ps : (kernel m z f).PosSemidef) (nz : ∀ n, z n ≠ 0)
    (mul : ∀ a b, z (a+b) = z a * z b)
    (prim : ∀ n : ℤ, |n| < 2*(m:ℤ) → z n = 1 → n = 0)
    {l r : ℤ} (hl : |l| < 2*(m:ℤ)) (hr : |r| < 2*(m:ℤ))
    (ne : l ≠ 0 ∨ r ≠ 0) : f l r = 0 := by
  obtain ⟨a,b,c,e,u,v⟩ := split hm l hl
  obtain ⟨A,B,C,E,U,V⟩ := split hm r hr
  rw [← e,← E]
  rcases ne with h|h
  · refine obstruction ps nz mul (a,A) (b,B) (b,C)
      (by simp [delta]) (by simp only [delta]; omega) l ?_ (fun hn => h (prim l hl hn))
    rw [← e]
    simp only [phase,plus,delta,U,V]
    ring
  · refine obstruction ps nz mul (a,A) (b,B) (c,B)
      (by simp only [delta]; omega) (by simp [delta]) r ?_ (fun hn => h (prim r hr hn))
    rw [← E]
    simp only [phase,plus,delta,u,v]
    ring

def special (m : ℕ) (n : ℤ) : Prop := n = 0 ∨ |n| = 2*(m:ℤ)

theorem shift {d : ℤ} (hm : 0 < m) (hd : |d| ≤ 2*(m:ℤ))
    (hn : d ≠ 0) :
    ∃ e : ℤ, |e-d| = 2*(m:ℤ) ∧ |e| < 2*(m:ℤ) := by
  rw [abs_le] at hd
  by_cases h : d < 0
  · refine ⟨d+2*m,?_,?_⟩
    · rw [add_sub_cancel_left,abs_of_nonneg (by omega)]
    · rw [abs_lt]; omega
  · refine ⟨d-2*m,?_,?_⟩
    · rw [sub_right_comm,sub_self,zero_sub,abs_neg,abs_of_nonneg (by omega)]
    · rw [abs_lt]; omega

/-- Fourier support throughout a complete set of centered residues. The
simultaneous half-period shift is supplied by equal parity of the unread pair. -/
theorem closedBox {z : ℤ → ℂ} {f : ℤ → ℤ → ℂ} (hm : 0 < m)
    (ps : (kernel m z f).PosSemidef) (nz : ∀ n, z n ≠ 0)
    (mul : ∀ a b, z (a+b) = z a * z b)
    (prim : ∀ n : ℤ, |n| < 2*(m:ℤ) → z n = 1 → n = 0)
    (cycle : ∀ a b c d, |c-a| = 2*(m:ℤ) → |d-b| = 2*(m:ℤ) → f a b = f c d)
    {l r : ℤ} (hl : |l| ≤ 2*(m:ℤ)) (hr : |r| ≤ 2*(m:ℤ)) (h : f l r ≠ 0) :
    special m l ∧ special m r := by
  by_cases hi : |l| < 2*(m:ℤ) ∧ |r| < 2*(m:ℤ)
  · have p := mt (openBox hm ps nz mul prim hi.1 hi.2) h
    push_neg at p
    exact ⟨Or.inl p.1, Or.inl p.2⟩
  by_cases a : l = 0
  · exact ⟨Or.inl a, Or.inr (by rw [a,abs_zero] at hi; omega)⟩
  by_cases b : r = 0
  · exact ⟨Or.inr (by rw [b,abs_zero] at hi; omega), Or.inl b⟩
  obtain ⟨u,hu,uu⟩ := shift hm hl a
  obtain ⟨v,hv,vv⟩ := shift hm hr b
  rw [cycle _ _ _ _ hu hv] at h
  have p := mt (openBox hm ps nz mul prim uu vv) h
  push_neg at p
  rw [p.1,zero_sub,abs_neg] at hu
  rw [p.2,zero_sub,abs_neg] at hv
  exact ⟨Or.inr hu,Or.inr hv⟩

#print axioms same
#print axioms split
#print axioms flat
#print axioms obstruction
#print axioms openBox
#print axioms shift
#print axioms closedBox
end
end SpinRows
