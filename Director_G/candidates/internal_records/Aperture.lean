import Std
namespace Aperture

def accepted (f : Int → Bool) (n j : Int) : Prop :=
  f j = true ∧ ∀ k, j < k → k < j+n → f k = false

theorem spacing {f : Int → Bool} {n i j : Int}
    (hi : accepted f n i) (hj : accepted f n j) (h : i<j) : i+n ≤ j := by
  apply Int.le_of_not_gt
  intro lt
  have e := hi.2 j h lt
  rw [hj.1] at e
  contradiction

theorem localStarts {f g : Int → Bool} {n i j : Int}
    (h : ∀ k, i-n < k → k < i+n → f k = g k)
    (hj : i-n < j) (hi : j ≤ i) :
    accepted f n j ↔ accepted g n j := by
  unfold accepted
  rw [h j hj (by omega)]
  constructor
  · rintro ⟨a,b⟩
    refine ⟨a,fun k u v => ?_⟩
    rw [← h k (by omega) (by omega)]
    exact b k u v
  · rintro ⟨a,b⟩
    refine ⟨a,fun k u v => ?_⟩
    rw [h k (by omega) (by omega)]
    exact b k u v

abbrev Site := Bool × Bool
abbrev Field := Int → Site
def W : Site := (true,true)
def step (f : Field) : Field := fun j =>
  ((f j).2,xor (xor (f j).1 (f j).2) ((f (j-1)).2 || (f (j+1)).2))
def rev (f : Field) : Field := fun j => ((f j).2,(f j).1)
def movie (f : Field) : Nat → Field
  | 0 => f
  | n+1 => step (movie f n)

theorem inverse (f : Field) : rev (step (rev (step f))) = f := by
  funext i
  simp only [rev,step]
  generalize f i = z
  generalize ((f (i - 1)).2 || (f (i + 1)).2) = u
  rcases z with ⟨x,y⟩
  cases x <;> cases y <;> cases u <;> rfl

def wall (f : Field) (j : Int) := f j = W ∧ f (j+1) = W
theorem keeps {f : Field} {j : Int} (h : wall f j) : wall (step f) j := by
  simp [wall,step,h.1,h.2,W]

-- The free sites are i and i+1. Only one is hidden.
def chamber (f : Field) (i : Int) := wall f (i-2) ∧ wall f (i+2)
def outside (f g : Field) (j : Int) := ∀ k, k ≠ j → f k = g k

theorem hidden {f g : Field} {i j : Int}
    (hf : chamber f i) (hg : chamber g i) (hj : j=i ∨ j=i+1) (he : outside f g j) :
    outside (step f) (step g) j := by
  have fl : f (i-1) = W := by rw [show i-1=i-2+1 by omega]; exact hf.1.2
  have gl : g (i-1) = W := by rw [show i-1=i-2+1 by omega]; exact hg.1.2
  have fr := hf.2.1
  have gr := hg.2.1
  intro k hk
  have eq := he k hk
  by_cases a : k=j-1
  · rcases hj with b|b
    · have s : k=i-2+1 := by omega
      rw [s,(keeps hf.1).2,(keeps hg.1).2]
    · have s : k=i := by omega
      rw [s] at eq ⊢
      simp [step,eq,fl,gl,W]
  by_cases c : k=j+1
  · rcases hj with b|b
    · have s : k=i+1 := by omega
      rw [s] at eq ⊢
      simp [step,eq,show i+1+1=i+2 by omega,fr,gr,W]
    · have s : k=i+2 := by omega
      rw [s,(keeps hf.2).1,(keeps hg.2).1]
  simp only [step,eq,he (k-1) (by omega),he (k+1) (by omega)]

theorem forever {f g : Field} {i j : Int} (hf : chamber f i) (hg : chamber g i)
    (hj : j=i ∨ j=i+1) (he : outside f g j) (n : Nat) :
    chamber (movie f n) i ∧ chamber (movie g n) i ∧
    outside (movie f n) (movie g n) j := by
  induction n with
  | zero => exact ⟨hf,hg,he⟩
  | succ n ih =>
    obtain ⟨u,v,w⟩ := ih
    exact ⟨⟨keeps u.1,keeps u.2⟩,⟨keeps v.1,keeps v.2⟩,hidden u v hj w⟩

def observed (f : Field) (back : Bool) (n : Nat) : Field :=
  movie (if back then rev f else f) n

theorem bothWays {f g : Field} {i j : Int} (hf : chamber f i) (hg : chamber g i)
    (hj : j=i ∨ j=i+1) (he : outside f g j) (back : Bool) (n : Nat) :
    outside (observed f back n) (observed g back n) j := by
  cases back with
  | false => exact (forever hf hg hj he n).2.2
  | true =>
    have rv : ∀ u : Field, chamber u i → chamber (rev u) i := by
      intro u hu
      obtain ⟨⟨a,b⟩,c,d⟩ := hu
      simp [chamber,wall,rev,a,b,c,d,W]
    have re : outside (rev f) (rev g) j := by
      intro k h
      simp only [rev,he k h]
    exact (forever (rv f hf) (rv g hg) hj re n).2.2

-- Free set in a tile of length 4m+2, without using a choice of tiling phase.
def free (m s i : Int) := ∃ j : Int, 0 ≤ j ∧ j < m ∧ (i=s+4*j+2 ∨ i=s+4*j+3)

theorem cover {m n s a : Int} (hm : 0<m) :
    (∀ i, free m s i → a ≤ i ∧ i < a+n) ↔ a ≤ s+2 ∧ s+4*m ≤ a+n := by
  constructor
  · intro h
    have l := h (s+2) ⟨0,by omega,by omega,by omega⟩
    have r := h (s+4*m-1) ⟨m-1,by omega,by omega,by omega⟩
    omega
  · intro h i h'
    obtain ⟨j,l,r,d⟩ := h'
    omega

theorem five {m s : Int} (hm : 0<m) :
    (∀ i, free m s i → 0 ≤ i ∧ i < 0+(4*m+2)) ↔ -2 ≤ s ∧ s ≤ 2 := by
  rw [cover hm]
  omega

theorem minimum {m n s a : Int} (hm : 0<m)
    (h : ∀ i, free m s i → a ≤ i ∧ i < a+n) : 4*m-2 ≤ n := by
  have u := (cover hm).mp h
  omega

#print axioms bothWays
#print axioms cover
#print axioms five
#print axioms minimum
#print axioms spacing
#print axioms localStarts
#print axioms inverse
#print axioms keeps
#print axioms hidden
#print axioms forever
end Aperture
