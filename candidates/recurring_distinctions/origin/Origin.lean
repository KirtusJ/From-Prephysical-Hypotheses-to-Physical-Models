import Mathlib
open Set Filter Topology
namespace SharedOrigin
abbrev Stream := ℕ → Fin 8
def tail (a : Fin 8) (x : Stream) := ∀ᶠ i in atTop, x i = a
def pointed (x : Stream) := tail 0 x ∨ tail 7 x

theorem denseTail (a : Fin 8) : Dense {x | tail a x} := by
  intro x
  let f : ℕ → Stream := fun n i => if i < n then x i else a
  have h : Tendsto f atTop (𝓝 x) := by
    apply tendsto_pi_nhds.mpr
    intro i
    apply tendsto_const_nhds.congr'
    filter_upwards [eventually_gt_atTop i] with n hn
    simp [f, hn]
  apply mem_closure_of_tendsto h
  filter_upwards with n
  filter_upwards [eventually_ge_atTop n] with i hi
  simp [f, Nat.not_lt.mpr hi]

theorem denseSides (b : Prop) : Dense {x | pointed x ↔ b} := by
  by_cases hb : b
  · exact (denseTail 0).mono fun _ hx => iff_of_true (Or.inl hx) hb
  apply (denseTail 3).mono
  intro x hx
  apply iff_of_false _ hb
  intro hp
  have ha : tail 3 x := hx
  rcases hp with h | h
  · obtain ⟨i, hi, hj⟩ := (ha.and h).exists
    exact (by decide : (3 : Fin 8) ≠ 0) (hi.symm.trans hj)
  · obtain ⟨i, hi, hj⟩ := (ha.and h).exists
    exact (by decide : (3 : Fin 8) ≠ 7) (hi.symm.trans hj)

theorem noLimit (yes : ℕ → Set Stream)
    (op : ∀ n, IsOpen (yes n)) (cl : ∀ n, IsClosed (yes n))
    (correct : ∀ x, ∀ᶠ n in atTop, x ∈ yes n ↔ pointed x) : False := by
  let side (b : Bool) (n : ℕ) := if b then yes n else (yes n)ᶜ
  let hit (p : Bool × ℕ) := ⋃ n ≥ p.2, side p.1 n
  have ho : ∀ p, IsOpen (hit p) := by
    intro p
    refine isOpen_iUnion fun n => isOpen_iUnion fun _ => ?_
    unfold side
    split
    · exact op n
    · exact (cl n).isOpen_compl
  have hd : ∀ p, Dense (hit p) := by
    rintro ⟨b,k⟩
    apply (denseSides (b = true)).mono
    intro x hx
    obtain ⟨n, hn, eq⟩ := ((eventually_ge_atTop k).and (correct x)).exists
    refine mem_iUnion₂.mpr ⟨n,hn,?_⟩
    change pointed x ↔ b = true at hx
    cases b <;> simp_all only [side, Bool.false_eq_true, if_false, if_true,
      mem_compl_iff, eq, hx, not_false_eq_true]
  obtain ⟨x,hx⟩ := (dense_iInter_of_isOpen ho hd).nonempty
  obtain ⟨k,hk⟩ := eventually_atTop.1 (correct x)
  by_cases h : pointed x
  · obtain ⟨n,hn,hy⟩ := mem_iUnion₂.mp (mem_iInter.mp hx (false,k))
    exact (show x ∉ yes n from hy) ((hk n hn).mpr h)
  · obtain ⟨n,hn,hy⟩ := mem_iUnion₂.mp (mem_iInter.mp hx (true,k))
    exact h ((hk n hn).mp hy)
#print axioms noLimit
end SharedOrigin
