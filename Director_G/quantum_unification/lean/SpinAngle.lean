import SpinRows

/- Untuned coupling. z(k)=exp(4 i theta k) need not be periodic.
The conclusion compares every original density entry with the entry
obtained by deleting the quadratic chirp. Its product weights factor out. -/
namespace SpinAngle
open SpinRows
open scoped ComplexOrder
noncomputable section

structure Phase (z : ℤ → ℂ) : Prop where
  mul : ∀ a b, z (a+b) = z a * z b
  nz : ∀ a, z a ≠ 0

variable {m : ℕ} {z : ℤ → ℂ} {f : ℤ → ℤ → ℂ}

theorem zero (h : Phase z) : z 0 = 1 := by
  apply mul_left_cancel₀ (h.nz 0)
  rw [← h.mul,zero_add,mul_one]

theorem flip (h : Phase z) {a : ℤ} (ha : z a = 1) :
    z (-a) = 1 := by
  have q := h.mul a (-a)
  rwa [ha,one_mul,add_neg_cancel,zero h,eq_comm] at q

theorem absolute (h : Phase z) {a b : ℤ} (ha : z a = 1) (hab : |a| = |b|) :
    z b = 1 := by
  rcases abs_eq_abs.mp hab with e|e
  · exact e ▸ ha
  · rw [e] at ha
    simpa using flip h ha

theorem multiples (h : Phase z) {a : ℤ} (ha : z a = 1)
    (k : ℤ) : z (a*k) = 1 := by
  have hp : ∀ n : ℕ, z (a*n) = 1 := by
    intro n
    induction n with
    | zero => simp [zero h]
    | succ n ih => rw [Nat.cast_succ,mul_add,mul_one,h.mul,ih,ha,one_mul]
  rcases le_total 0 k with e|e
  · simpa [Int.toNat_of_nonneg e] using hp k.toNat
  · have hd := flip h (hp (-k).toNat)
    simpa [Int.toNat_of_nonneg (neg_nonneg.mpr e)] using hd

theorem reach {d : ℤ} (hd : |d| ≤ 2*(m:ℤ)) :
    ∃ a b : Pair m, delta a b = d := by
  rw [abs_le] at hd
  let i := (max d 0 : ℤ).toNat
  let j := (max (-d) 0 : ℤ).toNat
  refine ⟨(⟨min i m, by omega⟩,⟨min j m, by omega⟩),
    (⟨j-m, by omega⟩,⟨i-m, by omega⟩),?_⟩
  simp only [delta]; omega

theorem edge (hm : 0 < m) (h : Phase z) (ps : (kernel m z f).PosSemidef)
    {l r : ℤ} (hl : |l| ≤ 2*(m:ℤ)) (hr : |r| ≤ 2*(m:ℤ)) (hf : f l r ≠ 0) :
    (|r| < 2*(m:ℤ) → z l = 1) ∧ (|l| < 2*(m:ℤ) → z r = 1) := by
  constructor
  · intro hh
    by_contra he
    obtain ⟨a,b,e⟩ := reach hl
    obtain ⟨A,B,C,E,U,V⟩ := SpinRows.split hm r hh
    apply hf
    rw [← e,← E]
    refine obstruction ps h.nz h.mul (a,A) (b,B) (b,C)
      (by simp [delta]) (by simp only [delta]; omega) l ?_ he
    rw [← e]
    simp only [phase,plus,delta,U,V]
    ring
  · intro hh
    by_contra he
    obtain ⟨a,b,c,e,u,v⟩ := SpinRows.split hm l hh
    obtain ⟨A,B,E⟩ := reach hr
    apply hf
    rw [← e,← E]
    refine obstruction ps h.nz h.mul (a,A) (b,B) (c,B)
      (by simp only [delta]; omega) (by simp [delta]) r ?_ he
    rw [← E]
    simp only [phase,plus,delta,u,v]
    ring

def JointPeriod (m : ℕ) (z : ℤ → ℂ) (f : ℤ → ℤ → ℂ) : Prop :=
  z (2*m) = 1 → ∀ a b c d, |c-a| = 2*(m:ℤ) → |d-b| = 2*(m:ℤ) → f a b = f c d

theorem supported (hm : 0 < m) (h : Phase z) (ps : (kernel m z f).PosSemidef)
    (hp : JointPeriod m z f)
    {l r : ℤ} (hl : |l| ≤ 2*(m:ℤ)) (hr : |r| ≤ 2*(m:ℤ)) (hf : f l r ≠ 0) :
    (|l| = 2*(m:ℤ) ∧ |r| = 2*(m:ℤ)) ∨ (z l = 1 ∧ z r = 1) := by
  have ee := edge hm h ps hl hr hf
  by_cases corn : |l| = 2*(m:ℤ) ∧ |r| = 2*(m:ℤ)
  · exact Or.inl corn
  right
  by_cases inside : |l| < 2*(m:ℤ) ∧ |r| < 2*(m:ℤ)
  · exact ⟨ee.1 inside.2,ee.2 inside.1⟩
  have he : z (2*(m:ℤ)) = 1 := by
    by_cases a : |l| = 2*(m:ℤ)
    · exact absolute h (ee.1 (by omega)) (by rw [a,abs_of_nonneg (show (0:ℤ) ≤ 2*m by omega)])
    · exact absolute h (ee.2 (by omega)) (by rw [abs_of_nonneg (show (0:ℤ) ≤ 2*m by omega)]; omega)
  by_cases a : l = 0
  · exact ⟨a.symm ▸ zero h,ee.2 (by rw [a,abs_zero]; omega)⟩
  by_cases b : r = 0
  · exact ⟨ee.1 (by rw [b,abs_zero]; omega), b.symm ▸ zero h⟩
  obtain ⟨u,hu,uu⟩ := shift hm hl a
  obtain ⟨v,hv,vv⟩ := shift hm hr b
  rw [hp he l r u v hu hv] at hf
  have ei := edge hm h ps uu.le vv.le hf
  have back : ∀ x y : ℤ, |y-x| = 2*(m:ℤ) → z y = 1 → z x = 1 := by
    intro x y e hy
    have hx : z (y-x) = 1 :=
      absolute h he (by rw [e,abs_of_nonneg (show (0:ℤ) ≤ 2*m by omega)])
    have ht := h.mul (y-x) x
    rwa [sub_add_cancel,hy,hx,one_mul,eq_comm] at ht
  exact ⟨back l u hu (ei.1 vv),back r v hv (ei.2 uu)⟩

theorem endpoints {a b : ℤ} (ha : |a| ≤ (m:ℤ)) (hb : |b| ≤ (m:ℤ))
    (h : |a-b| = 2*(m:ℤ)) : a = -b := by
  rw [abs_le] at ha hb
  by_cases hz : 0 ≤ a-b
  · rw [abs_of_nonneg hz] at h; omega
  · rw [abs_of_neg (by omega : a-b < 0)] at h; omega

theorem erase (hm : 0 < m) (h : Phase z) (ps : (kernel m z f).PosSemidef)
    (hp : JointPeriod m z f) (a b c d : ℤ)
    (ha : |a| ≤ (m:ℤ)) (hb : |b| ≤ (m:ℤ)) (hc : |c| ≤ (m:ℤ)) (hd : |d| ≤ (m:ℤ)) :
    z (a*b-c*d) * f (a-c) (b-d) = f (a-c) (b-d) := by
  by_cases hf : f (a-c) (b-d) = 0
  · simp [hf]
  have aa : |a-c| ≤ 2*(m:ℤ) := by rw [abs_le] at ha hc ⊢; omega
  have bb : |b-d| ≤ 2*(m:ℤ) := by rw [abs_le] at hb hd ⊢; omega
  rcases supported hm h ps hp aa bb hf with pair|pair
  · have he : a*b-c*d = 0 := by rw [endpoints ha hc pair.1,endpoints hb hd pair.2]; ring
    rw [he,zero h,one_mul]
  · rw [show a*b-c*d = (a-c)*b+(b-d)*c by ring,h.mul,multiples h pair.1,
      multiples h pair.2,one_mul,one_mul]

#print axioms zero
#print axioms flip
#print axioms absolute
#print axioms multiples
#print axioms reach
#print axioms edge
#print axioms supported
#print axioms endpoints
#print axioms erase
end
end SpinAngle
