import Std

namespace PortReader

abbrev Perm := List Nat
def perms : List Perm := [[0,1,2,3],[0,1,3,2],[0,2,1,3],[0,2,3,1],[0,3,1,2],[0,3,2,1],[1,0,2,3],[1,0,3,2],[1,2,0,3],[1,2,3,0],[1,3,0,2],[1,3,2,0],[2,0,1,3],[2,0,3,1],[2,1,0,3],[2,1,3,0],[2,3,0,1],[2,3,1,0],[3,0,1,2],[3,0,2,1],[3,1,0,2],[3,1,2,0],[3,2,0,1],[3,2,1,0]]

def applyP (p : Perm) (a : Nat) := p[a]?.getD 99
def step (x y : Perm) (a e : Nat) :=
  match e with
  | 1 => applyP x a
  | 2 => applyP y a
  | 3 => applyP y (applyP x a)
  | _ => a

/- 0,1 are silent. 2 reports false. Further states report true.
Check both liveness and safety at tick ends. -/
def check (x y : Perm) (want : Bool) (cap : Nat) (w : List Nat) : Bool :=
  let next := fun (z : Nat × Bool × Bool) (e : Nat) =>
    let a := step x y z.1 e
    let right := if want then a > 2 else a = 2
    (a, z.2.1 && (a < 2 || decide right), z.2.2 || decide right)
  let rec loop : Nat → Nat × Bool × Bool → Bool
    | 0, _ => false
    | n+1, z =>
      let s := w.foldl next z
      if s.1 == 0 then s.2.1 && s.2.2 else loop n s
  loop cap (0,true,false)

-- Necessary tests on size four. X1 and Y1 alone can occur first
-- for both answers, and at least one has to move the initial state.
def possible (x y : Perm) : Bool :=
  applyP x 0 ≤ 1 && applyP y 0 ≤ 1 && (applyP x 0 != 0 || applyP y 0 != 0) &&
    check x y false 4 [3]

def noneFour : Bool := perms.all fun x => perms.all fun y =>
  if possible x y then
    perms.all fun u =>
      if check u y true 4 [3,2] then
        perms.all fun v =>
          !(check x v true 4 [1,3] && check u v true 4 [2,1] && check u v true 4 [3])
      else true
  else true

def permOK (p : Perm) (n : Nat) : Bool :=
  (p.length == n) && p.all (fun v => v < n) && p.eraseDups.length == n

def x0 : Perm := [4,1,2,3,0]
def x1 : Perm := [1,0,2,3,4]
def y0 : Perm := [3,4,2,0,1]
def y1 : Perm := [0,2,1,3,4]

set_option maxRecDepth 14000
set_option maxHeartbeats 8000000

theorem distinct : perms.length = 24 ∧ perms.eraseDups.length = 24 ∧
    perms.all (fun p => permOK p 4) = true := by decide +kernel

theorem exclusion : noneFour = true := by decide +kernel

theorem reversible : [x0,x1,y0,y1].all (fun p => permOK p 5) = true := by decide +kernel

def phases00 : List (List Nat) := [[1,2],[2,1],[3]]
def phases01 : List (List Nat) := [[1,1,2,1,2],[1,2,1,1,2],[1,2,1,2,1],[1,2,1,3],[1,2,2],[1,3,1,2],[2,1,1,2,1],[2,1,2,1,1],[2,1,2],[2,1,3,1],[2,2,1],[2,3],[3,1,2,1],[3,2]]
def phases10 : List (List Nat) := [[1,1,2],[1,2,1,2,2],[1,2,1],[1,2,2,1,2],[1,2,3,2],[1,3],[2,1,1],[2,1,2,1,2],[2,1,2,2,1],[2,1,2,3],[2,2,1,2,1],[2,3,2,1],[3,1],[3,2,1,2]]
def phases11 : List (List Nat) := [[1,1,1,2],[1,1,2,1],[1,1,3],[1,2,1,1],[1,2,2,2],[1,2],[1,3,1],[2,1,1,1],[2,1,2,2],[2,1],[2,2,1,2],[2,2,2,1],[2,2,3],[2,3,2],[3,1,1],[3,2,2],[3]]

theorem five : phases00.all (check x0 y0 true 5) = true ∧
    phases01.all (check x0 y1 true 5) = true ∧
    phases10.all (check x1 y0 true 5) = true ∧
    phases11.all (check x1 y1 false 5) = true := by decide +kernel

#print axioms five
#print axioms distinct
#print axioms exclusion
#print axioms reversible
end PortReader
