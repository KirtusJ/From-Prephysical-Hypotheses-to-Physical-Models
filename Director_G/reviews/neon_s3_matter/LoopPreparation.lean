import Std

namespace LoopPreparation
-- Write the electric phase as z=(a+i*b)/d. The sign amplitude after the
-- second resonant pulse is -i sqrt(3) (1+z)/4, up to common phase.
theorem amplitude_norm (a b d : Int) (unit : a*a+b*b=d*d) :
    3*((d+a)*(d+a)+b*b) = 6*(d*d+d*a) := by
  simp only [Int.add_mul, Int.mul_add]
  rw [Int.mul_comm a d]
  omega

-- After clearing the positive denominator, sign mass 1/2 is equivalent
-- to cos(phi)=1/3. This version also covers irrational phases by using
-- only their real parts, represented here as the rational a/d.
theorem balanced (a : Int) (d : Nat) :
    3*((d:Int)+a) = 4*d ↔ 3*a = d := by omega

-- The plaquette 2-chi has values 0,3,2 on identity, rotations, reflections.
-- A pulse of 2*pi/3 gives class exponents in units of -2*pi/3.
theorem resonance : ([0,3,2] : List Nat).map (fun n => n % 3) = [0,0,2] := by decide

#print axioms amplitude_norm
#print axioms balanced
end LoopPreparation
