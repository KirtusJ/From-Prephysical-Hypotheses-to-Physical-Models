import GaussMove

/- Probability identities in the last two layers of the 40-label experiment.
   The raw equalities themselves are checked separately with the actual lists.
   All port variables here are ordinary probabilities. -/
namespace Routes

theorem one_sign {a b g y x : ℝ}
    (first : a/16 + b/16 = g/8 + g/16)
    (second : b/16 + y = g/8 + g/16)
    (third : a/16 + y = g/16 + x) :
    a+b=3*g ∧ 2*a=g+16*x := by
  constructor <;> linarith

theorem forty {ap bp gp xp yp am bm gm xm ym : ℝ}
    (norm : ap+bp+gp+am+bm+gm=1)
    (first_p : ap/16 + bp/16 = gp/8 + gp/16)
    (second_p : bp/16 + yp = gp/8 + gp/16)
    (third_p : ap/16 + yp = gp/16 + xp)
    (first_m : am/16 + bm/16 = gm/8 + gm/16)
    (second_m : bm/16 + ym = gm/8 + gm/16)
    (third_m : am/16 + ym = gm/16 + xm)
    (both : xp+xm=gp/4) :
    gp+gm=1/4 ∧ ap+am=5/8-(am+bm+gm)/2 ∧ bp+bm=1/8+(am+bm+gm)/2 := by
  obtain ⟨hp,dp⟩ := one_sign first_p second_p third_p
  obtain ⟨hm,dm⟩ := one_sign first_m second_m third_m
  refine ⟨?_,?_,?_⟩ <;> linarith

/-- A robust bound after compressing all error sources into the last relations.
    The linear program verifies a sharper bound directly on individual wires. -/
theorem forty_stability {ap bp gp xp am bm gm xm δ η ζ : ℝ}
    (norm : ap+bp+gp+am+bm+gm=1)
    (sp : |ap+bp-3*gp| ≤ δ)
    (sm : |am+bm-3*gm| ≤ δ)
    (dp : |2*ap-gp-16*xp| ≤ η)
    (dm : |2*am-gm-16*xm| ≤ η)
    (joint : |xp+xm-gp/4| ≤ ζ) :
    |ap+am+(am+bm+gm)/2-5/8| ≤ 3*δ/4+η+8*ζ := by
  rw [abs_le] at *
  obtain ⟨_,_⟩ := sp
  obtain ⟨_,_⟩ := sm
  obtain ⟨_,_⟩ := dp
  obtain ⟨_,_⟩ := dm
  obtain ⟨_,_⟩ := joint
  constructor <;> linarith

#print axioms one_sign
#print axioms forty
#print axioms forty_stability
end Routes
