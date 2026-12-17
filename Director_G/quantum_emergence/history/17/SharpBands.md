# Updated rate proof proposed for disproof

17 December 2026, 20:23 UTC. At this writing, Scale20 was asked about the changing variance across scales with specific hint and no coefficient. I have not read that answer. Prior blind and disclosed reviews at E2 and of the leading ratio are background.

C=sqrt(pi)*exp(3/2)/2. L=1/(M_N-2). h=log log N. Claim
L=h+5/2 log h−log C+o(1).
The leading proof is weaker because it uses a single tilt threshold and an inefficient collection of lower witnesses. Sharpen BOTH as follows.

Upper. Symmetrise. Terminal bias d has law mu weighted by f at N divided by N. Place mass N d² dmu at y=−log d² in [0,inf), omitting d=0. Total tau=1−D, D=(M_N−2)(1−1/N). For k even, x even nonnegative, u=x²/(2k), A=(x²−k)/2, a=(k+x)/2, b=(k−x)/2. Define
L(d)=prod_{i<a}(1−2i/N+d) prod_{i<b}(1−2i/N−d) / prod_{i<k}(1−i/N).
This is the correct hypergeometric likelihood for an individual admissible terminal bias. L0=L(0) even if 0 not admissible. Let w=k d². Nonnegativity at k requires B=N(1−L0)/k ≤ 1+integral J d tau, J=(L_even(d)−L0)/w. Exact. Take s running from 30 log h to log N−30 log h, k largest even ≤e^s. Let target U between 3/2 and 3h, x nearest even to sqrt(2k U). Then B=U−1/2+o(1/h). Pair k even central factors, log L0 at x=0 is k/(2N)+O(k²/N²); incremental product ratio when changing x to 2r=x pairs indices k+2i vs k−2i−2, sum first-order -(2r²)/N, error O(kr²/N²). This avoids separate k²/N losses.

J: The first b paired factors have product ≤exp(−b d²) relative to L0. If the rarer sign count at the terminal is <b both terms vanish, since d is on the actual lattice. All remaining x factors for the larger term ≤exp(x|d|/(1−2k/N)); for the smaller term either they have a zero or their product ≤exp(−x|d|) (sharpen pair via the even coefficients). By averaging the polynomial in the unpaired factors directly, every even product coefficient is bounded by (x/(1−2k/N))^{2i}/(2i)!. Thus J≤ L0 [exp(−b d²) cosh(x|d|/(1−2k/N))−1]/w. With v=e^{s−y}=e^s d², errors permit a fixed positive envelope
J ≤ (U−1/2+o(1/h)) 1[v<1] + K_U(v)
where K_U(v)=max(0,(F−1−(U−1/2+tiny)v)/v) below v=1, and F/v above, all multiplied by harmless (1+o(h^{-3})), F=exp(−(1−eps)v/2)cosh(sqrt(2(U+eps)v)), eps=h^{-6} suffices. Choose tangent coefficient equal to actual F' at 0. Then integral K_U(v)dlog v ~ (sqrt(pi)/2) exp(U) U^{-3/2}, uniformly as U→infty within window. Below 1 Taylor gives K_U≤v poly(U)e^{O(sqrt U)}, above use t=sqrt(v) and complete the square in exp(−(1−eps)t²/2 + sqrt(2(U+eps))t). Main integral exp(U)*sqrt(2pi)/(2U)^{3/2}. End tails |s−y|>h² have pointwise o(1/h) throughout.

Put Z(s)=D+tau([0,s]), q(s)=1/Z(s). By the leading bound q initially ~h (can avoid prior by assuming q(0)≤2h else done). For fixed j≤q<j+b0, choose U=j+b0+3/2, small fixed mesh b0>0. For j near zero start at 1 since Z≤1. Then Z(U−1/2)−1≥1/(j+b0) and integral K must supply this. The length of this band in s, deleting strips of width h² at either end, is at most
(1+o(1))(j+b0) * [1/j−1/(j+b0)] * integral K_U dlog v.
Reason: tau in the OPEN band interval has at most this mass difference, independent of atoms on its endpoints. Outside tails cost o(1/h). The log measure of the removed strips summed over bands is negligible. Rough O(1+exp(U)) estimates suffice for small j. Summing up from the top exact qmax=1/D down in b0 increments gives limsup log(N)/(C exp(qmax) qmax^{-5/2}) ≤ b0/(1−exp(−b0)); send b0→0. qmax=L+o(1) when ≤2h. This proves the stated lower bound on L.

Attainment. Pick fixed eta>0 and large L, define q(s) with q(0)=L, q' = −(1+eta) e^{−q} q^{5/2}/C down to L/2. With Z=1/q, density rho=Z'=(1+eta)sqrt(q)exp(−q)/C. Duration T≈C exp(L)L^{-5/2}/(1+eta). For 0≤k≤N with log N≤T use
 f=k−A/L+ integral_0^T rho(y) [H_even(t)−1−A t²]/t² dy
where H(t)=(1+t)^a (1−t)^b and t=e^{-y/2}. Then drift 1, f(0)=0 and f(1,1)=2+1/L exactly. For k>=1, put s=log k and u=x²/(2k) as above. For y>s, w=kt²<1 use H_even≥(1−bt²)(1+binom(x,2)t²)≥1+A t²−(u/2)w² (take x nonnegative), hence loss ≤u sup rho/2. For 0≤y≤s the −1/w cost ≤sup rho and quadratic updates Z(s). Thus
 f/k ≥1−(u−1/2)/q(s)−(1+u/2)sup rho+integral_0^s rho(y) H_even(t)dy/w.
Easy when u≤q+1/4. For q+1/4≤u≤2L, need the last integral bounded below by (1-o(1))rho(s) sqrt(pi)/2 exp(u) u^{-3/2}. Near t0=x/k this is Laplace's estimate, with uniform lower constant from height k I(t0)≥u, I(t)=((1+t)log(1+t)+(1−t)log(1−t))/2. For t0≤L^{-1/8}, t=t0+z/sqrt(k) for bounded z: exponent kI(t0)−z²(1+o(1))/2. Integrate z on expanding fixed intervals. Factor 1/2 cancels 2 in dy, giving coefficient 1/(2u)^{3/2}. rho(y)=(1+o(1))rho(s) since |s−y|≤O(log L). For t0≥L^{-1/8} use z∈[−1,0]. From I(t)+(t0−t)atanh t≥t0²/2−(t0−t)²/2+t^4/12, gain grows unboundedly even at extreme x=k. For u>2L the same left half interval and rho(0) suffice with an absolute factor.

Consequently in the middle range q times the positive integral is at least
 (1+eta/2) exp(u−q−3/2) (q/u)^{3/2}.
Compare to u−q−1/2. For bounded gap use exp(z)≥1+z; larger gaps the exponential dominates. Errors from sup rho vanish. This proves uniform positivity. Choose L=h+2.5 log h−log C+small constant and eta smaller. Then log N≤T for all sufficiently large N, finishing both bounds.

To test: endpoints of the mass bands (overshoots), even k vs odd N, hypergeometric zeros, power of q, coefficient from ds and 1/2, uniform Taylor budget and saturation. No priority or physical emergence claimed.
