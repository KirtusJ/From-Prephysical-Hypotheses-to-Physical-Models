import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace TreeFrames

structure H where
  r : ℝ
  i : ℝ
  j : ℝ
  k : ℝ

def prod (p q : H) : H :=
  ⟨p.r*q.r-p.i*q.i-p.j*q.j-p.k*q.k,
   p.r*q.i+p.i*q.r+p.j*q.k-p.k*q.j,
   p.r*q.j-p.i*q.k+p.j*q.r+p.k*q.i,
   p.r*q.k+p.i*q.j-p.j*q.i+p.k*q.r⟩
def sq (p : H) := p.r^2+p.i^2+p.j^2+p.k^2
def star (p : H) : H := ⟨p.r,-p.i,-p.j,-p.k⟩
def add (p q : H) : H := ⟨p.r+q.r,p.i+q.i,p.j+q.j,p.k+q.k⟩
def opp (p : H) : H := ⟨-p.r,-p.i,-p.j,-p.k⟩
def scale (c : ℝ) (p : H) : H := ⟨c*p.r,c*p.i,c*p.j,c*p.k⟩
def split (q p v : H) : H × H := (add p v,prod q (add p (opp v)))
noncomputable def join (q s d : H) : H × H :=
  (scale (1/2) (add s (prod (star q) d)),scale (1/2) (add s (opp (prod (star q) d))))

theorem multiplicative (p q : H) : sq (prod p q) = sq p * sq q := by
  unfold sq prod
  dsimp
  ring

theorem conjugate (q v : H) (hq : sq q = 1) : prod (star q) (prod q v) = v := by
  have h : prod (star q) (prod q v) = scale (sq q) v := by
    simp only [prod,star,scale,sq,H.mk.injEq]
    exact ⟨by ring,by ring,by ring,by ring⟩
  rw [h,hq]
  simp [scale]

theorem child_swap (q p v : H) : split (opp q) v p = split q p v := by
  simp only [split,opp,add,prod,Prod.mk.injEq,H.mk.injEq]
  repeat' first | apply And.intro | ring

theorem recover (q p v : H) (hq : sq q = 1) :
    join q (split q p v).1 (split q p v).2 = (p,v) := by
  simp only [split,join,conjugate q _ hq]
  cases p
  cases v
  simp only [scale,add,opp,Prod.mk.injEq,H.mk.injEq]
  repeat' first | apply And.intro | ring

theorem diagonal (q p : H) : split q p p = (scale 2 p, ⟨0,0,0,0⟩) := by
  simp only [split,opp,add,prod,scale,Prod.mk.injEq,H.mk.injEq]
  repeat' first | apply And.intro | ring

theorem pole (q : H) (hq : sq q = 1) (hi : q.i = 0) (hj : q.j = 0) (hk : q.k = 0) :
    q.r = 1 ∨ q.r = -1 := by
  simp [sq,hi,hj,hk] at hq
  exact hq

theorem dimensions (k r : ℕ) (hr : 1 ≤ r) (hk : r ≤ k) :
    4*k+r-1 + 4*(k-r) + 1 = 5*k + 3*(k-r) ∧ 5*k + 3*(k-r) = 8*k-3*r := by
  omega

#print axioms multiplicative
#print axioms conjugate
#print axioms child_swap
#print axioms recover
#print axioms diagonal
#print axioms pole
#print axioms dimensions
end TreeFrames
