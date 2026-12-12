import Std
namespace GoldenFlux
-- At n=60 there are at most 3*(61*62/2) complex output slots.
theorem support_bound : 3*(61*62/2) < 76^2 := by decide
-- Units below are parts per billion in amplitude norm. The factor 1/S
-- from the link approximation can act on the accumulated error.
theorem per_tick (n e : Nat) (hn : n<60) (h : e ≤ 154*n) :
    (1000000000+1)*e+153*1000000000 ≤ 154*(n+1)*1000000000 := by omega
-- 9240/S is the final state bound. Include nearest-ppm display rounding.
theorem probability_error :
    2*9240*1000000000+9240^2+500000000000 <
      19*1000000000000 := by decide
#print axioms per_tick
end GoldenFlux
