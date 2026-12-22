# Exact Lean statements

`pairSum f` is Σ_{i<j} f i j over `Fin n`: `∑ p ∈ univ.filter (fun p : Fin n × Fin n => p.1 < p.2), f p.1 p.2`.
All theorems are in namespace `SdLean`. Every one listed has axioms `propext`, `Classical.choice`, `Quot.sound` only.

## Statement 1 (`SignSum.lean`)

```lean
theorem control : pairSum (fun i j : Fin 3 => (![1,-1,1] : Fin 3 → ℤ) i * (![1,-1,1] : Fin 3 → ℤ) j) = -1
theorem two_mul_pairSum_sign {n : ℕ} (s : Fin n → ℤ) (hs : ∀ i, s i = 1 ∨ s i = -1) :
    2 * pairSum (fun i j => s i * s j) = (∑ i, s i) ^ 2 - n
theorem pairSum_sign_ge_odd {n : ℕ} (hn : Odd n) (s : Fin n → ℤ) (hs : ∀ i, s i = 1 ∨ s i = -1) :
    -((n : ℝ) - 1) / 2 ≤ ((pairSum (fun i j => s i * s j) : ℤ) : ℝ)
theorem pairSum_sign_ge {n : ℕ} (s : Fin n → ℤ) (hs : ∀ i, s i = 1 ∨ s i = -1) :
    -(n : ℝ) / 2 ≤ ((pairSum (fun i j => s i * s j) : ℤ) : ℝ)
-- alt n i = (-1)^i
theorem attained_odd {n : ℕ} (hn : Odd n) :
    ((pairSum (fun i j => alt n i * alt n j) : ℤ) : ℝ) = -((n : ℝ) - 1) / 2
theorem attained_even {n : ℕ} (hn : Even n) :
    ((pairSum (fun i j => alt n i * alt n j) : ℤ) : ℝ) = -(n : ℝ) / 2
-- corr p s i j = ∑ ω, p ω * (s ω i * s ω j)
theorem pairSum_corr_ge_odd {Ω : Type*} [Fintype Ω] {n : ℕ} (hn : Odd n) (p : Ω → ℝ)
    (hp : ∀ ω, 0 ≤ p ω) (h1 : ∑ ω, p ω = 1) (s : Ω → Fin n → ℤ)
    (hs : ∀ ω i, s ω i = 1 ∨ s ω i = -1) : -((n : ℝ) - 1) / 2 ≤ pairSum (corr p s)
theorem pairSum_corr_ge  -- the same without `hn`, bound -(n : ℝ) / 2
```

Against the paper (FORM F10): same statement. "Every probability average" is over a finite sample space. The sign vectors form a finite set, so any distribution on them has this form. That remark is not itself in Lean.

## Statement 2 (`Contrast.lean`)

```lean
-- E is any complex inner-product space; contrast v w = 2 * (inner v w).re / (‖v‖ ^ 2 + ‖w‖ ^ 2)
theorem pairSum_contrast_ge {n : ℕ} (v : Fin n → E) (hv : ∀ i, v i ≠ 0) :
    -(n : ℝ) / 2 ≤ pairSum fun i j => contrast (v i) (v j)
theorem pairSum_contrast_ge_complex {n : ℕ} (v : Fin n → ℂ) (hv : ∀ i, v i ≠ 0) :
    -(n : ℝ) / 2 ≤ pairSum fun i j =>
      2 * (conj (v i) * v j).re / (Complex.normSq (v i) + Complex.normSq (v j))
theorem pairSum_contrast_ge_coord {n d : ℕ} (v : Fin n → Fin d → ℂ) (hv : ∀ i, v i ≠ 0) :
    -(n : ℝ) / 2 ≤ pairSum fun i j =>
      2 * (∑ k, conj (v i k) * v j k).re
        / (∑ k, Complex.normSq (v i k) + ∑ k, Complex.normSq (v j k))
```

Against the paper (FORM F6, Z6-11): the inequality in its full generality. **Not formalised:** the equality classification (equality iff the unit vectors sum to 0 within every class of equal norms), which F6 also states and the brief did not ask for.

The proof is not the one in Z6-11. It replaces the integral over s with an algebraic elimination of one index at a time (`cauchy_nonneg`), so Lean has checked the result and not the README's integral argument.

## Statement 3 (`Closure.lean`)

```lean
theorem count_of_gram (Y : Matrix n n ℂ) (D : ℂ)
    (h : ∀ i j, Y i j = 0 ∨ Complex.abs (Y i j) = 1) (hY : Yᴴ * Y = D • (1 : Matrix n n ℂ)) :
    (∀ j, (colCount Y j : ℂ) = D) ∧ (∀ i, (rowCount Y i : ℂ) = D)
structure IsClassStep (M D : ℕ) (A : Matrix n n ℂ) : Prop where
  entry : ∀ i j, A i j = 0 ∨ A i j ^ M = 1
  col : ∀ j, colCount A j = D
  row : ∀ i, rowCount A i = D
  gram : Aᴴ * A = (D : ℂ) • (1 : Matrix n n ℂ)
-- controlled C = ∑ x, stdBasisMatrix x x 1 ⊗ₖ C x
theorem closure_iff [Nonempty W] [Nonempty R] {M a : ℕ} (hM : M ≠ 0) (ha : a ≠ 0)
    {A : Matrix W W ℂ} (hA : IsClassStep M a A) (C : W → Matrix R R ℂ) (D : ℕ) :
    IsClassStep M D ((A ⊗ₖ (1 : Matrix R R ℂ)) * controlled C) ↔
      ∃ c, D = a * c ∧ ∀ x, IsClassStep M c (C x)
theorem closure_iff'  -- the same for controlled C * (A ⊗ₖ 1)
```

Against the paper (SPECIFICATION section 2, statement 1): the lemma and the strengthened "if and only if" in both orders, including the degree formula. `IsClassStep.of_gram` is the remark that D1's count clause follows from its other two.

Hypotheses the paper leaves implicit, explicit here: M ≥ 1, degree of A at least 1, W and R non-empty. The degree condition matters: with a = 0, A = 0 and the product is 0 whatever the C_x are.

**Not formalised:** the two corollaries (controlled permutations; the A ⊗ B version with its counterexample). The brief did not ask for them.
