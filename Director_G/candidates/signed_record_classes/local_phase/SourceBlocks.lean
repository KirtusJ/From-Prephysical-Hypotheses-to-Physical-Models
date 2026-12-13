import Mathlib

namespace SourceBlocks

/- Coordinates are in tensor order A,B,T. Sym specifies the ten independent
upper triangle entries of an arbitrary real symmetric matrix on A,B. -/
abbrev Bit := Fin 2
def z (i : Bit) : ℝ := if i = 0 then 1 else -1
def flip (i : Bit) : Bit := if i = 0 then 1 else 0
def unitEntry (i j : Bit) : ℝ := if i = j then 1 else 0
def sym (R : ℕ → ℕ → ℝ) (a b c d : Bit) : ℝ :=
  let i := 2*a.val + b.val
  let j := 2*c.val + d.val
  R (min i j) (max i j)

noncomputable def contrast (R : ℕ → ℕ → ℝ) (a b c d : Bit) : ℝ :=
  (sym R a b c d - z a*z b*z c*z d *
    sym R (flip a) (flip b) (flip c) (flip d))/2

/-- Exact reconstruction of the difference from the two partial traces.
This is specific to parity dephasing of a real symmetric input. -/
theorem twoPlanes (R : ℕ → ℕ → ℝ) (a b c d : Bit) :
    2*contrast R a b c d =
      (contrast R a 0 c 0 + contrast R a 1 c 1)*unitEntry b d +
      unitEntry a c*(contrast R 0 b 0 d + contrast R 1 b 1 d) := by
  fin_cases a <;> fin_cases b <;> fin_cases c <;> fin_cases d <;>
    norm_num [contrast, sym, flip, z, unitEntry, min_def, max_def] <;> ring_nf

/-- Off-diagonal pairs in the two sign bases, with coefficients x and -y.
The factor 1/2 comes from the two normalized sign vectors. -/
noncomputable def delta (x y : ℝ) (a b t c d u : Bit) : ℝ :=
  if a = b ∧ c = d then
    (if t = 0 ∧ u = 1 then x*z a - y*z c
     else if t = 1 ∧ u = 0 then x*z c - y*z a else 0) / 2
  else 0

theorem dropSource (x y : ℝ) (b t d u : Bit) :
    let r := (x-y)/2 * z b * unitEntry b d * (1 - unitEntry t u)
    (delta x y 0 b t 0 d u + delta x y 1 b t 1 d u = r) ∧
    (delta x y b 0 t d 0 u + delta x y b 1 t d 1 u = r) := by
  fin_cases b <;> fin_cases t <;> fin_cases d <;> fin_cases u <;>
    norm_num [delta, z, unitEntry] <;> ring_nf

theorem dropThird (x y : ℝ) (a b c d : Bit) :
    delta x y a b 0 c d 0 + delta x y a b 1 c d 1 = 0 := by
  simp [delta]

#print axioms twoPlanes
#print axioms dropSource
#print axioms dropThird
end SourceBlocks
