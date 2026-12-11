import Std
namespace PiFlux
abbrev G := Int × Int
def add (u v : G) : G := (u.1+v.1,u.2+v.2)
def mul (u v : G) : G := (u.1*v.1-u.2*v.2,u.1*v.2+u.2*v.1)
def prodCoef (a b : List G) (n : Nat) := ((List.range (n+1)).map fun k =>
    mul (a[k]?.getD (0,0)) (b[n-k]?.getD (0,0))).foldl add (0,0)
def f : List G := [(-3,0),(1,0),(-1,0),(3,0)]
def g : List G := [(-9,0),(-1,-2),(1,-2),(9,0)]
def a : List G := [(-52,-129),(-114,-104),(72,-63)]
def b : List G := [(-20,43),(44,20),(-24,21)]
theorem bezout : (List.range 6).map (fun n => add (prodCoef a f n) (prodCoef b g n)) =
    [(336,0),(0,0),(0,0),(0,0),(0,0),(0,0)] := by decide
#print axioms bezout
end PiFlux
