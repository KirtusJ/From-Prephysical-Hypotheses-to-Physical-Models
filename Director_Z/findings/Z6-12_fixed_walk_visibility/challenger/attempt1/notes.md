CONTROL: g = 1 + 0.5i, |g|^2 = 1 + 0.25 = 1.25 (= 5/4).
Predicates fixed before first run (see chal.py docstring).
Run 1 (chal.py) killed after 12 min: per-element python loop too slow; no result file written. Rewritten vectorised as chal2.py with same predicates.
Run 2: python3 chal2.py result2.txt (exit 0, 46 s). All P1-P7 pass. Last T at which rank rises = 4.
(c) derivation: orthogonal columns must share support or have disjoint support (overlap 1 gives a single nonzero product).
 So columns pair into complementary supports: 3 partitions x C(4,2)=6 column assignments x (16 x 4)^2 = 73728.
