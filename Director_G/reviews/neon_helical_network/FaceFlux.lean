import Std
namespace FaceFlux

-- The physical instance is multiplication of unit-modulus complex numbers.
-- Right multipliers also work for arbitrary groups under this ratio convention.
structure GroupOps (G : Type) where
  mul : G → G → G
  inv : G → G
  one : G
  assoc : ∀ x y z, mul (mul x y) z = mul x (mul y z)
  oneL : ∀ x, mul one x = x
  oneR : ∀ x, mul x one = x
  invL : ∀ x, mul (inv x) x = one
  invR : ∀ x, mul x (inv x) = one

variable {F G : Type}
def ratio (g : GroupOps G) (a b : G) := g.mul b (g.inv a)
def delta (g : GroupOps G) (a b : G) := g.mul (g.inv a) b

theorem cancel_multiplier (g : GroupOps G) (a c : G) :
    delta g a (g.mul a c) = c := by
  unfold delta
  rw [←g.assoc,g.invL,g.oneL]

theorem apply_delta (g : GroupOps G) (a b : G) : g.mul a (delta g a b)=b := by
  unfold delta
  rw [←g.assoc,g.invR,g.oneL]

theorem ratio_times_source (g : GroupOps G) (a b : G) : g.mul (ratio g a b) a=b := by
  unfold ratio
  rw [g.assoc,g.invL,g.oneR]

theorem right_cancel (g : GroupOps G) (a b u : G) (h : g.mul a u=g.mul b u) : a=b := by
  have t := congrArg (fun x => g.mul x (g.inv u)) h
  simpa [g.assoc, g.invR, g.oneR] using t

theorem shift_preserves_ratios (g : GroupOps G) (a b c : G) :
    ratio g (g.mul a c) (g.mul b c) = ratio g a b := by
  apply right_cancel g _ _ (g.mul a c)
  rw [ratio_times_source, ←g.assoc, ratio_times_source]
theorem equal_edge_delta (g : GroupOps G) (a b u v : G)
    (h : ratio g a b = ratio g u v) : delta g a u = delta g b v := by
  have h1 : g.mul b (delta g a u) = v := by
    calc
      g.mul b (delta g a u) = g.mul (ratio g a b) u := (g.assoc b (g.inv a) u).symm
      _ = g.mul (ratio g u v) u := congrArg (fun x => g.mul x u) h
      _ = v := ratio_times_source g u v
  rw [←h1,cancel_multiplier]

-- Paths may traverse a measured directed edge in either direction.
inductive Path (edge : F → F → Prop) : F → F → Prop
  | stay (v) : Path edge v v
  | forward {s u v} : Path edge s u → edge u v → Path edge s v
  | backward {s u v} : Path edge s u → edge v u → Path edge s v

theorem component_constant (g : GroupOps G) (edge : F → F → Prop) (f h : F → G)
    (data : ∀ u v, edge u v → ratio g (f u) (f v) = ratio g (h u) (h v))
    {s v : F} (p : Path edge s v) : delta g (f s) (h s) = delta g (f v) (h v) := by
  induction p with
  | stay => rfl
  | forward _ e ih => exact ih.trans (equal_edge_delta _ _ _ _ _ (data _ _ e))
  | backward _ e ih => exact ih.trans (equal_edge_delta _ _ _ _ _ (data _ _ e)).symm

theorem reconstruction (g : GroupOps G) (edge : F → F → Prop) (f h : F → G) (root : F)
    (connected : ∀ v, Path edge root v)
    (data : ∀ u v, edge u v → ratio g (f u) (f v) = ratio g (h u) (h v)) :
    ∃ c, (∀ v, g.mul (f v) c = h v) ∧ (∀ d, (∀ v, g.mul (f v) d=h v) → d=c) := by
  refine ⟨delta g (f root) (h root), ?_, ?_⟩
  · intro v
    rw [component_constant g edge f h data (connected v)]
    exact apply_delta _ _ _
  · intro d hd
    rw [←hd root,cancel_multiplier]

theorem anchor_removes_ambiguity (g : GroupOps G) (edge : F → F → Prop)
    (f h : F → G) (root : F) (connected : ∀ v, Path edge root v)
    (data : ∀ u v, edge u v → ratio g (f u) (f v)=ratio g (h u) (h v))
    (anchor : f root = h root) : ∀ v, f v=h v := by
  intro v
  have step := component_constant g edge f h data (connected v)
  have atRoot : delta g (f root) (h root) = g.one := by
    unfold delta
    rw [anchor,g.invL]
  calc f v = g.mul (f v) g.one := (g.oneR _).symm
       _ = g.mul (f v) (delta g (f v) (h v)) := congrArg (g.mul (f v)) (atRoot.symm.trans step)
       _ = h v := apply_delta _ _ _

#print axioms shift_preserves_ratios
#print axioms component_constant
#print axioms reconstruction
#print axioms anchor_removes_ambiguity
end FaceFlux
