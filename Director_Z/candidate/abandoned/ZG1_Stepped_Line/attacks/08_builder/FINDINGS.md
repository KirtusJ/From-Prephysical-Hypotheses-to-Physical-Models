# zg1_build1 FINDINGS (builder; same model family as the director; 2026-12-05)

Notation. rho_x = 2x2 block of rho at site x; q_x = tr rho_x; r_x = 2 Re rho((x,+),(x,-));
s_y = Re[ e^{2 i theta} sum_a ( rho0((y-1,a),(y+1,+)) - rho0((y-1,a),(y+1,-)) ) ]; B_t(y) = C(t,(t+y)/2)/2^t; * = convolution over sites.
"Count from rho0" = Proposition 2 applied to the diagonal of rho0: position weight B_t * q.

L1 (tick, from 1.3). (W rho W*)((x+b,b),(x'+b',b')) = 1/2 sum_{a,a'} h(b,a) h(b',a') e^{-i theta (x-x')} rho((x,a),(x',a')).  PROVED (definition of W expanded).
L2 (split). (W rho W*)((x+b,b),(x+b,b)) = (q_x + b r_x)/2.  PROVED: in L1 put x=x', b=b'; phase is 1; b=+1: h=1,1 gives the sum of all four entries
   = q_x + 2 Re rho_x(+,-); b=-1: h(-,+)=1, h(-,-)=-1 gives q_x - 2 Re rho_x(+,-).  COMPUTED also (A3, C1).
   Consequence: "1/2,1/2 regardless of rail coherence" is FALSE in general (A5 FAILS, 160 of 300; e.g. rail state (|+>+|->)/sqrt2 moves right with weight 1). It holds iff Re rho_x(+,-) = 0.
L3 (rails at one site come from different sites). (W rho W*)((y,+),(y,-)) = 1/2 e^{2 i theta} sum_{a,a'} h(+,a)h(-,a') rho((y-1,a),(y+1,a')).
   PROVED: (y,+) is reached only from site y-1 and (y,-) only from site y+1; L1 with x=y-1, x'=y+1. Hence if rho has no entries between
   sites at distance exactly 2 (in particular if rho is site-block-diagonal), every site block of W rho W* is diagonal in the rails.

THEOREM A (site read, arbitrary rho0).  PROVED; COMPUTED exactly on 600 states, t<=7, theta=2 pi k/16 (A3, A4).
 Let sigma_0 = rho0, sigma_{t+1} = sum_x P_x W sigma_t W* P_x, u_t = diagonal, pi_t = position weight. Then
 (i)  u_1(x+b,b) = (q_x + b r_x)/2;  pi_1(y) = (B_1*q)(y) + (r_{y-1} - r_{y+1})/2.
 (ii) sigma_1 is site-block-diagonal with 2 Re sigma_1((y,+),(y,-)) = s_y; u_2(y+b,b) = (pi_1(y) + b s_y)/2; pi_2(z) = (B_1*pi_1)(z) + (s_{z-1}-s_{z+1})/2.
 (iii) for t >= 2 sigma_t is diagonal in the vertex basis, and for t >= 2: u_{t+1}(x+b,b) = (u_t(x,+)+u_t(x,-))/2; pi_t = B_{t-2} * pi_2.
 (iv) pi_t = B_t * q for all t  iff  r == 0 and s == 0.
 (v)  sigma_t equals the vertex-read state for all t >= 1 iff sigma_1 is vertex-diagonal iff sum_{a,a'} h(-,a') rho0((y-1,a),(y+1,a')) = 0 for all y.
 Proof. (i) L2; the site read does not change diagonal entries. (ii) the off-diagonal entry is L3 (the read keeps within-site entries); then L2 applied to sigma_1,
 whose q is pi_1 and whose r is s. (iii) sigma_1 is site-block-diagonal, so by L3 the site blocks of W sigma_1 W* are rail-diagonal, and the read removes the
 rest: sigma_2 is vertex-diagonal. A vertex-diagonal state is site-block-diagonal with r == 0, so by induction (L3, L2) sigma_t is vertex-diagonal and splits
 1/2,1/2 for all t >= 2. (iv) "if": pi_1 = B_1*q, pi_2 = B_2*q, pi_t = B_{t-2}*B_2*q. "only if": t=1 forces r_{y-1} = r_{y+1} for all y; |r_x| <= 2|rho_x(+,-)|
 <= 2 sqrt(rho_x(+,+)rho_x(-,-)) <= q_x, so sum|r_x| <= 1, r -> 0 at infinity, and a 2-periodic sequence tending to 0 is 0. Then t=2 forces s_{z-1} = s_{z+1};
 |s_y| <= sum_{a,a'} sqrt(rho0((y-1,a),(y-1,a)) rho0((y+1,a'),(y+1,a'))) <= q_{y-1}+q_{y+1}, summable, so s == 0. (v) vertex read and site read differ only on
 within-site off-diagonal entries; by L3 these are the stated sums at t=1; if they vanish the two states agree at t=1 and then (iii) gives agreement for ever. QED

COROLLARY A' (target (a)).  PROVED; COMPUTED exactly: 6 starts x 16 theta x t<=16 (A1, A2).
 From a single start vertex (x0,a0), any theta, any t >= 1: the site-read state EQUALS the vertex-read state (as operators), so by Proposition 3 its position weight
 is C(t,(t+y-x0)/2)/2^t and its vertex weights are c_t. (rho0 = delta: r == 0 and all distance-2 entries vanish.) More generally this holds for every rho0 with r == 0
 and no entries between sites at distance exactly 2; coherences at other distances, and purely imaginary rail coherence, do not matter.
 Remark (PROVED by the same L3, not separately computed): the same holds for any read that keeps the diagonal, removes all entries between different sites and
 multiplies within-site entries by anything (partial rail read, differing per tick or per site).

THEOREM C (target (c): Proposition 3 for arbitrary rho0, vertex read, p = 1).  PROVED; COMPUTED exactly on 600 states, t <= 7 (C1).
 u_1(x+b,b) = (q_x + b r_x)/2; for t >= 1, u_{t+1}(x+b,b) = (u_t(x,+)+u_t(x,-))/2; hence
 pi_t(y) = (B_t*q)(y) + [ (B_{t-1}*r)(y-1) - (B_{t-1}*r)(y+1) ]/2, independent of theta,
 and the weights equal the count from diag(rho0) at every t iff they do at t = 1 iff r == 0 (Re rho0((x,+),(x,-)) = 0 at every site).
 Proof. L2 for the first tick; afterwards the state is diagonal and Proposition 3's argument applies; pi_t = B_{t-1}*pi_1; "only if" as in A(iv). QED
 So Proposition 3 as worded ("from v0") is the case r == 0; for a rail superposition at one site it is false already at t = 1.

TARGET (b): REFUTED.  COMPUTED (float scan, 2560 triples, 201 p values) and two witnesses confirmed in exact arithmetic (E1, E2).
 TV distance from the count is not monotone in p. Witnesses (start (0,+1)):
  position: theta = 2 pi 15/16, t = 20, p = 11/40 -> 7/25: TVpos 0.012956811996... -> 0.014604664638...
  vertex:   theta = 2 pi 7/16,  t = 18, p = 57/200 -> 29/100: TVvert 0.020326906365... -> 0.021740236049...
 Smallest t with a violation on the grid: 5 for position (theta = 2 pi 25/64, p near 0.71, +3e-6), 8 for vertex weights. None found for t <= 4 (COMPUTED on the grid only).
 At theta = 2 pi/8: t = 8 is monotone on the grid (the SPECIFICATION's instance stands); TVpos increases at t = 18 between p = 0.055 and 0.06 by 1.8e-4 (float).
 CONJECTURED, not examined: monotonicity for t <= 4; monotonicity of some other distance.

FAILED PREDICATES KEPT: A5 (1/2,1/2 split for arbitrary rail states), B1, B2 (monotone TV in p).
