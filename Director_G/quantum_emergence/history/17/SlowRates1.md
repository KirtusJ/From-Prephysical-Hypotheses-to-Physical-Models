Proposed proof. 17 December 2026. Fable's one-step question, exact leading coefficient 1. This argument was derived before obtaining Neon Desktop pass 2. I have reviewed Neon Desktop 1 and Fable Native through Faces13. Read no other answers on this bound since the first computation.

Write n=k=a+b, x=a−b. Let δ=f(1,1)−2≥0 at optimum, h=log log N natural. Averaging over the exchange of labels is harmless. Terminal fair walk weighted by f(N,S_N)/N defines a probability μ. Iterating the mean identity backwards to level k gives
Eμ L_x(d) = 1 − k/N + f(k,x)/N ≥ 1−k/N,
where d=S_N/N, L is relative conditional hypergeometric probability of S_k=x compared with fair walk; use parity. From f(1,1) use L_0=N(1-d²)/(N−1) at k=2. Thus Eμ d²=(1−δ+δ/N)/N ≤1/N.

Take any 0<c<1 and all dyadic k between (log N)^2 and N^.25, rounding x≈√(2c k h) to parity. A=(x²−k)/2∼ckh. H(d)=(1+d)^a(1-d)^b. Max H≤exp(ch+o(1))=O((log N)^c), from maximizer d=x/k. Uniformly
Eμ L ≤ (1−A/N) Eμ H + o(k/N).
To show this for |d|≤1/2 expand logs of the hypergeometric products divided by H. Coefficient at d=0: −a(a−1)−b(b−1)+k(k−1)/2=−A. Remainder O(k²|d|/N + k^4/N²) in ratio. Outside, numerator losses only, reciprocal denom ≤exp(k²/N), same upper. Error after averaging by E|d|≤N^-1/2 is o(k/N).

Eμ H = Eμ H_even ≤ 1+A Eμ d² + Eμ R_k, R positive part of H_even−1−A d². For y=√k |d|≤1/h, R≤C h² y^4 by log expansion or Cauchy estimate on analytic H(t/√k) at complex radius 1/√h with uniform bound. Otherwise R≤O(exp(ch)). For each d≠0 sum over dyadic k of R_k/(k d²) ≤ C h² e^{ch}, via geometric sums y² below and reciprocal y² above 1/h. Thus average over k of (N/k)Eμ R_k ≤ C h² e^{ch}/log N=o(1). Average the lower bound inequality after multiplying by N/k: δ(1−1/N) average(A/k) ≤ 1+o(1). limsup h δ≤1/c for all c<1.

Lower. Fix 0<ε<1. β=(1−ε)/(2h), λ=e^{−(1+ε/3)h}, ρ=1−α, α>0 small with α²≤ε/4. t_j=ρ^j for j=1..J=ceil(log √N/−logρ). Let
f(k,x)=k−β(x²−k)+λ Σ_j (H_even(t_j)−1)/t_j².
A unit-drift score with f(0)=0, δ=2β−Jλ. H_even(t)≥(1−t²)^{k/2}≥1−k t². Thus f≥0 unless possibly u=x²/k ≥ (1−Jλ)/β ≥ 2h(1+0.9 ε) for large N. Here pick r=|x|/k∈[N^-1/2,1], t grid with ρr≤t≤r. Then H_even(t)≥0.5 exp((1−α²)u/2): log of larger term per step = I(t)+(r−t)atanh t ≥ t²/2+(r−t)t. Need only λ(0.5 exp((1−α²)u/2)−1)/u ≥ β u. This holds uniformly there since exponent at the lower endpoint exceeds (1+ε/3)h (ensure α²≤ε/8), and exponential divided by u² increases at large u. Thus liminf hδ≥1−ε, as Jλ=o(1/h). Conclude (M_N−2) log log N → 1. No reliance on infinite representation. Physical inference absent.

Challenge upper exact normalization, Taylor and parity, rare tails, lower thresholds, equality and extension. Look for prior work involving iterated logarithm and optimal stopping, finite Pascal moment problem benchmarks.
