import Origin
open Set Filter
namespace SharedOrigin

-- Under local soundness a report of absence misses some unpointed input,
-- even with a countable set of possible reporting events.
theorem missedAbsence (report : ℕ → Set Stream)
    (closed : ∀ n, IsClosed (report n))
    (sound : ∀ n x, x ∈ report n → ¬ pointed x) :
    ∃ x, ¬ pointed x ∧ ∀ n, x ∉ report n := by
  let three (k : ℕ) := ⋃ i ≥ k, {x : Stream | x i = 3}
  have ho : ∀ k, IsOpen (three k) := by
    intro k
    refine isOpen_iUnion fun i => isOpen_iUnion fun _ => ?_
    exact (isOpen_discrete ({3} : Set (Fin 8))).preimage (show Continuous (fun x : Stream => x i) from continuous_apply i)
  have hd : ∀ k, Dense (three k) := by
    intro k
    apply (denseTail 3).mono
    intro x hx
    change ∀ᶠ i in atTop, x i = 3 at hx
    obtain ⟨i,hi,h⟩ := ((eventually_ge_atTop k).and hx).exists
    exact mem_iUnion₂.mpr ⟨i,hi,h⟩
  let tests (p : Bool × ℕ) := if p.1 then three p.2 else (report p.2)ᶜ
  have op : ∀ p, IsOpen (tests p) := by
    rintro ⟨b,k⟩
    cases b
    · exact (closed k).isOpen_compl
    · exact ho k
  have de : ∀ p, Dense (tests p) := by
    rintro ⟨b,k⟩
    cases b
    · apply (denseTail 0).mono
      intro x hx hr
      exact sound k x hr (Or.inl hx)
    · exact hd k
  obtain ⟨x,hx⟩ := (dense_iInter_of_isOpen op de).nonempty
  refine ⟨x,?_,fun n => mem_iInter.mp hx (false,n)⟩
  have ne : ∀ a : Fin 8, a ≠ 3 → ¬ tail a x := by
    intro a ha h
    obtain ⟨k,hk⟩ := eventually_atTop.mp h
    have ht : x ∈ three k := mem_iInter.mp hx (true,k)
    obtain ⟨i,hi,he⟩ := mem_iUnion₂.mp ht
    exact ha ((hk i hi).symm.trans he)
  exact fun h => h.elim (ne 0 (by decide)) (ne 7 (by decide))

#print axioms missedAbsence
end SharedOrigin
