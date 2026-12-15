import Std

/- Closing the gauge on a possibly infinite graph of bounded diameter.
The relation E includes loops (to catch repeated vertices) and all
added short edges. The analytical input is consistency on induced cycles
of at most 2D+1 edges and positivity on connected short chains.
A parent is a chosen step toward a fixed root. -/
namespace WindowCycles
variable {X : Type} {E : X → X → Prop} {s : X → X → Bool}
def Path (G : X → X → Prop) (u : Nat → X) (n : Nat) : Prop :=
  ∀ i, i < n → G (u i) (u (i+1))

def Induced (E : X → X → Prop) (u : Nat → X) (n : Nat) : Prop :=
  ∀ i j, i+1 < j → j ≤ n → j-i < n → ¬ E (u i) (u j)

def Linked (G : X → X → Prop) (x y : X) (n : Nat) : Prop :=
  ∃ u : Nat → X, u 0 = x ∧ u n = y ∧ Path G u n

theorem reverse {G : X → X → Prop} {x y : X} {n : Nat}
    (sym : ∀ a b, G a b → G b a) (p : Linked G x y n) : Linked G y x n := by
  obtain ⟨u,a,b,c⟩ := p
  refine ⟨fun j => u (n-j),by simpa using b,by simpa using a,?_⟩
  intro i hi
  apply sym
  have h := c (n-(i+1)) (by omega)
  rwa [show n-(i+1)+1 = n-i by omega] at h

theorem join {G : X → X → Prop} {x y z : X} {m n : Nat}
    (a : Linked G x y m) (b : Linked G y z n) : Linked G x z (m+n) := by
  obtain ⟨u,l,r,c⟩ := a
  obtain ⟨v,i,j,d⟩ := b
  refine ⟨fun t => if t ≤ m then u t else v (t-m),by simpa using l,?_,?_⟩
  · by_cases e : m+n ≤ m
    · have z0 : n = 0 := by omega
      subst n
      simp [r,← i,j]
    · simp [e,show m+n-m=n by omega,j]
  intro t h
  by_cases h0 : t < m
  · simp only [if_pos (by omega : t ≤ m),if_pos (by omega : t+1 ≤ m)]
    exact c t h0
  · by_cases e : t = m
    · subst t
      simp only [if_pos (Nat.le_refl _),if_neg (by omega : ¬m+1 ≤ m),r]
      have q := d 0 (by omega)
      rw [i] at q
      rwa [show m+1-m=1 by omega]
    · simp only [if_neg (by omega : ¬t ≤ m),if_neg (by omega : ¬t+1 ≤ m)]
      rw [show t+1-m=t-m+1 by omega]
      exact d _ (by omega)

theorem shortcut {G : X → X → Prop} {u : Nat → X} {n : Nat} (p : Path G u n)
    {i j : Nat} (ij : i+1 < j) (top : j ≤ n) (edge : G (u i) (u j)) :
    Linked G (u 0) (u n) (n-(j-i-1)) := by
  let skip := j-i-1
  refine ⟨fun k => u (if k ≤ i then k else k+skip),by simp,?_,?_⟩
  · have q : ¬ n-(j-i-1) ≤ i := by omega
    simp only [if_neg q,show n-(j-i-1)+skip=n by unfold skip;omega]
  · intro k h
    dsimp only
    by_cases r : k < i
    · rw [if_pos (by omega : k ≤ i),if_pos (by omega : k+1 ≤ i)]
      exact p _ (by omega)
    · by_cases e : k = i
      · subst k
        rw [if_pos (Nat.le_refl _),if_neg (by omega : ¬ i+1 ≤ i)]
        rw [show i+1+skip=j by unfold skip;omega]
        exact edge
      · rw [if_neg (by omega : ¬ k ≤ i),if_neg (by omega : ¬ k+1 ≤ i)]
        rw [show k+1+skip=k+skip+1 by omega]
        exact p _ (by unfold skip;omega)

theorem closePaths (G E : X → X → Prop) (B : Nat)
    (loop : ∀ x, G x x)
    (simple : ∀ (u : Nat → X) n, 2 ≤ n → n ≤ B → Path G u n →
        E (u 0) (u n) → Induced E u n → G (u 0) (u n)) :
    ∀ n, n ≤ B → ∀ x y, Linked G x y n → E x y → G x y := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro hn x y conn goal
    obtain ⟨u, rfl, rfl, path⟩ := conn
    by_cases z : n = 0
    · subst n; exact loop _
    by_cases o : n = 1
    · subst n; exact path 0 (by decide)
    by_cases h : ∃ i j, i+1<j ∧ j≤n ∧ j-i<n ∧ E (u i) (u j)
    · obtain ⟨i,j,a,b,c,d⟩ := h
      have sub : Linked G (u i) (u j) (j-i) := by
        refine ⟨fun k => u (i+k),rfl,?_,?_⟩
        · exact congrArg u (show i+(j-i)=j by omega)
        intro k q
        exact path (i+k) (by omega)
      have chord := ih _ c (by omega) _ _ sub d
      exact ih _ (by omega : n-(j-i-1)<n) (by omega) _ _ (shortcut path a b chord) goal
    · exact simple u n (by omega) hn path goal fun i j a b c d => h ⟨i,j,a,b,c,d⟩

def agrees (E : X → X → Prop) (s : X → X → Bool) (g : X → Bool) (x y : X) : Prop :=
  E x y ∧ s x y = (g x != g y)

theorem along (g : X → Bool) {u : Nat → X} {n : Nat}
    (p : Path (fun x y => g x = g y) u n) : g (u 0) = g (u n) := by
  induction n with
  | zero => rfl
  | succ n ih => exact Eq.trans (ih (fun i h => p i (by omega))) (p n (by omega))

theorem forced (root : X) (D : Nat)
    (symm : ∀ x y, E x y → E y x) (diag : ∀ x, E x x)
    (same : ∀ x y, E x y → s x y = s y x) (pos : ∀ x, s x x = false)
    (g : X → Bool)
    (rootPaths : ∀ x, ∃ n, n ≤ D ∧ Linked (agrees E s g) root x n)
    (simple : ∀ (u : Nat → X) n, 2 ≤ n → n ≤ D+D → Path (agrees E s g) u n →
        E (u 0) (u n) → Induced E u n → agrees E s g (u 0) (u n))
    (short : ∀ x y, ∃ n, Linked (fun a b => E a b ∧ s a b = false) x y n) :
    ∀ x y, E x y → s x y = false := by
  have sym : ∀ x y, agrees E s g x y → agrees E s g y x := by
    intro a b p
    refine ⟨symm _ _ p.1,?_⟩
    rw [← same _ _ p.1,p.2]
    cases g a <;> cases g b <;> rfl
  have loop : ∀ x, agrees E s g x x := by
    intro x
    exact ⟨diag x,by rw [pos];cases g x <;> rfl⟩
  have all : ∀ a b, E a b → agrees E s g a b := by
    intro a b hab
    obtain ⟨m,ma,u⟩ := rootPaths a
    obtain ⟨n,nb,v⟩ := rootPaths b
    exact closePaths _ _ (D+D) loop simple (m+n) (by omega) a b (join (reverse sym u) v) hab
  intro x y xy
  obtain ⟨n,u,rfl,rfl,p⟩ := short x y
  have z : g (u 0) = g (u n) := by
    apply along (n:=n) g
    intro i hi
    have pair := p i hi
    have ratio := (all _ _ pair.1).2
    rw [pair.2] at ratio
    change g (u i) = g (u (i+1))
    cases h1 : g (u i) <;> cases h2 : g (u (i+1)) <;> rw [h1,h2] at ratio <;> first | rfl | contradiction
  rw [(all _ _ xy).2,z]
  cases g (u n) <;> rfl

def marks (s : X → X → Bool) (P : X → X) : Nat → X → Bool
 | 0, _ => false
 | n+1, x => s (P x) x != marks s P n (P x)

def tree (s : X → X → Bool) (P : X → X) (d : X → Nat) (x : X) : Bool :=
  marks s P (d x) x

theorem treePaths (s : X → X → Bool) {P : X → X} {d : X → Nat} {o : X}
    (root : ∀ x, d x = 0 → x=o)
    (parent : ∀ x n, d x = n+1 → E (P x) x ∧ d (P x) = n) :
    ∀ n x, d x = n → Linked (agrees E s (tree s P d)) o x n := by
  intro n
  induction n with
  | zero =>
    intro x h
    exact ⟨fun _ => x,root x h,rfl,fun i hi => False.elim (Nat.not_lt_zero i hi)⟩
  | succ n ih =>
    intro x length
    obtain ⟨edge,dp⟩ := parent x n length
    have aligned : agrees E s (tree s P d) (P x) x := by
      refine ⟨edge,?_⟩
      unfold tree
      rw [length,dp,marks]
      cases s (P x) x <;> cases marks s P n (P x) <;> rfl
    apply join (ih (P x) dp)
    refine ⟨fun i => if i=0 then P x else x,rfl,rfl,?_⟩
    intro i hi
    have e : i=0 := by omega
    subst i
    exact aligned

/-- Only holonomy on induced cycles and short-chain positivity are
needed once a depth-D tree of the augmented graph has been chosen. -/
theorem allPositive (o : X) (D : Nat) (P : X → X) (d : X → Nat)
    (root : ∀ x, d x = 0 → x=o)
    (parent : ∀ x n, d x = n+1 → E (P x) x ∧ d (P x) = n)
    (depth : ∀ x, d x ≤ D)
    (symm : ∀ x y, E x y → E y x) (diag : ∀ x, E x x)
    (same : ∀ x y, E x y → s x y = s y x) (pos : ∀ x, s x x = false)
    (simple : ∀ g (u : Nat → X) n, 2 ≤ n → n ≤ D+D → Path (agrees E s g) u n →
        E (u 0) (u n) → Induced E u n → agrees E s g (u 0) (u n))
    (short : ∀ x y, ∃ n, Linked (fun a b => E a b ∧ s a b = false) x y n) :
    ∀ x y, E x y → s x y = false :=
  forced o D symm diag same pos (tree s P d)
    (fun x => ⟨d x,depth x,treePaths s root parent _ _ rfl⟩)
    (simple _) short

#print axioms reverse
#print axioms join
#print axioms shortcut
#print axioms closePaths
#print axioms along
#print axioms forced
#print axioms treePaths
#print axioms allPositive
end WindowCycles
