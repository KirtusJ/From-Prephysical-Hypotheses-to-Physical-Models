# Predicates fixed before any run (final challenge, manuscript.tex only)
Conventions: B_t(2k-t)=C(t,k)/2^t; start (0,+1); tick U=S H M_V; histories a_1..a_t; x_s=x_{s-1}+a_s.
Tolerance for float comparisons: 1e-12 (double precision on sums of <=2^7 terms of size 2^-t; observed errors ~1e-16).
P0 control: B_5(1) = 5/16 (exact Fraction).
P1 W5 3-bit run (Thm w5) and 2-bit run (Cor twobits): 28 classes over 32 histories at t=5; same partition.
P2 simulated (state-vector, not history formula) 2-bit run at 200 random V (seed 1): vertex law == binomial vertex law.
P3 t-3 construction at t=6,7 (2-bit writes + [a=-1] into fresh bit after ticks 5..t-1): vertex law binomial at 200 random V; merges some pair.
P4 split first coin p, random V and p (seed 2): TV(quantum joint, classical joint same writes) == |cos(V1-V-1)|/8
    for W5 3-bit, 2-bit, and t-3 runs at t=6,7. Also the four excesses of Prop hidden for W5 mask numbering.
P5 exhaustive (independent of kappa): one-bit tag space rank = (t^2+t+2)/2; quotient by end-vertex functions rank (t-1)(t-2)/2.
    Over all subspaces W of the quotient (t=3,4,5): (a) t<=4: no merging partition passes the site criterion;
    (b) t=5: number of subspaces 2825, merging 2481, passing-and-merging 52, distinct partitions 679, passing partitions exactly 2
    (full separation, W5); least dims 3 and 2; (c) no dim<=1 subspace passes at t=5 (1-bit cannot give binomial position law at all V).
    Also report vertex-form counts. Also Rem everyV: 76 subgroups pass at V=0 but fail criterion, 7 partitions.
