import LabelSums

/- Exact fixed-denominator induction step. E is a signed residual, not assumed
   positive. A single unchanged slot is the only dynamical comparison. -/
namespace Routes
open Finset
noncomputable section
set_option maxHeartbeats 800000
variable {ι : Type} [Fintype ι] [DecidableEq ι]
structure Residual (k : ℕ) (E : Row ι → ι → ℝ) : Prop where
  total : ∀ x, level k x → ∑ l, E x l = 0
  smaller : ∀ x, level k x → (∀ l, ¬oddG (x l)) → ∀ i, E x i = 0
  units : k = 1 → ∀ x, level k x → ∀ i j, wt (x i) = 1 → wt (x j) = 1 → E x i = E x j
  stay : ∀ x, level k x → ∀ {i j}, i ≠ j → ∀ {u v}, pair (x i) (x j) u v →
    ∀ l, l ≠ i → l ≠ j → E x l = E (edit x i j u v) l

variable {E : Row ι → ι → ℝ} {k : ℕ}
theorem even_zero (H : Residual (k+1) E) (x : Row ι) (hx : level (k+1) x)
    (l : ι) (a : ¬ oddG (x l)) : E x l = 0 := by
  by_cases g : ∀ i, ¬ oddG (x i)
  · exact H.smaller x hx g l
  push_neg at g
  obtain ⟨i,hi⟩ := g
  obtain ⟨j,d,hj⟩ := secondOdd hx hi
  obtain ⟨u,v,P,U,V⟩ := align hi hj
  have li : l ≠ i := by rintro rfl; contradiction
  have lj : l ≠ j := by rintro rfl; contradiction
  rw [H.stay x hx d P l li lj]
  exact even_zero H _ (edit_level hx d P) l (by rwa [edit_l x li lj])
termination_by (slots oddG x).card
decreasing_by exact decrease d hi U V

theorem sum_zero (H : Residual (k+1) E) {x : Row ι} (hx : level (k+1) x)
    {i j : ι} (d : i ≠ j) (a : oddG (x i)) (b : oddG (x j)) : E x i + E x j = 0 := by
  obtain ⟨u,v,P,U,V⟩ := align a b
  have L := edit_level hx d P
  have e := (sumIff d (H.stay x hx d P)).mp ((H.total x hx).trans (H.total _ L).symm)
  rw [even_zero H _ L i (by rwa [edit_i]),even_zero H _ L j (by rwa [edit_j x d]),add_zero] at e
  exact e

theorem triangle_zero (H : Residual (k+1) E) {x : Row ι} (hx : level (k+1) x)
    {i j l : ι} (d : i ≠ j) (li : l ≠ i) (lj : l ≠ j)
    (a : oddG (x i)) (b : oddG (x j)) (c : oddG (x l)) : E x i = 0 := by
  linarith only [sum_zero H hx d a b, sum_zero H hx li c a, sum_zero H hx lj c b]

theorem deep_zero (size : 4 ≤ Fintype.card ι) (H : Residual (k+2) E)
    (x : Row ι) (hx : level (k+2) x) (i j : ι) (d : i ≠ j)
    (a : oddG (x i)) (b : oddG (x j)) : E x i = 0 := by
  by_cases t : ∃ l, l ≠ i ∧ l ≠ j ∧ oddG (x l)
  · obtain ⟨l,li,lj,c⟩ := t
    exact triangle_zero H hx d li lj a b c
  push_neg at t
  obtain ⟨l,li,lj,c⟩ := oneSlot hx d a b t
  obtain ⟨s,si,sj,sl⟩ := extra size i j l
  rcases (notOdd _).mp (t s si sj) with hs|hs
  · obtain ⟨u,v,P,U,V⟩ := alignOnce c hs
    rw [H.stay x hx sl.symm P i li.symm si.symm]
    exact deep_zero size H _ (edit_level hx sl.symm P) i j d
      (by rwa [edit_l x li.symm si.symm]) (by rwa [edit_l x lj.symm sj.symm])
  · obtain ⟨u,v,P,U,V⟩ := mismatch c hs
    rw [H.stay x hx sl.symm P i li.symm si.symm]
    exact triangle_zero H (edit_level hx sl.symm P) d li lj
      (by rwa [edit_l x li.symm si.symm]) (by rwa [edit_l x lj.symm sj.symm]) (by rwa [edit_i])
termination_by (slots onceG x).card
decreasing_by
  apply decrease sl.symm c
  · unfold onceG twiceG at *; omega
  · unfold onceG twiceG at *; omega

theorem fixed_zero (size : 4 ≤ Fintype.card ι) (H : Residual (k+1) E)
    {x : Row ι} (hx : level (k+1) x) (i : ι) : E x i = 0 := by
  by_cases a : oddG (x i)
  · obtain ⟨j,d,b⟩ := secondOdd hx a
    cases k with
    | zero =>
      have t := small_pair hx d a b
      linarith only [sum_zero H hx d a b, H.units rfl x hx i j t.1 t.2]
    | succ k => exact deep_zero size H x hx i j d a b
  · exact even_zero H x hx i a

#print axioms even_zero
#print axioms sum_zero
#print axioms deep_zero
#print axioms fixed_zero
end
end Routes
