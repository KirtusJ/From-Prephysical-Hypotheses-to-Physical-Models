# Binary trajectory memory under time subdivision

Write the observed coordinate as a deterministic sign $f(h)$ of a finite hidden state, and let $P$ be one stationary homogeneous stochastic step with full-support invariant law. Uniform hidden stationarity is sufficient; all constructions below have it and balance the two readouts. For a rotation $\exp[-i\pi X/(2q)]$, the coordinate swap at lag $q$ requires $P^qf=-f$ at every hidden start. Lag zero reads the starting bit.

**Forced endpoint alone.** The sharp state count is $2^{1+\nu_2(q)}$. The $L^2$ contraction of $P$ under its stationary law and the identity $P^{2q}f=f$ force $\|P^nf\|_2=\|f\|_2=1$ at all lags. As $|P^nf|\le1$, full support forces every conditional expectation to be a sign. Every hidden start therefore determines one entire future binary word. Its primitive period $d$ divides $2q$ and shifting it by $q$ complements it. Thus $d$ is even, $q\bmod d=d/2$, and $\nu_2(d)=1+\nu_2(q)$. Each successor shifts the word by one slot, so its $d$ distinct shifts require $d$ distinct states. A cycle of the stated minimum length, with one half labeled 0 and the other 1, attains the bound.

**Complete support at every observed lag.** Suppose that at all nonmultiples of $q$ both possible outcomes must occur conditional on either observed start bit. If the chain is irreducible its word orbits form a single orbit. A smaller period would force a swap before $q$, so the sharp count is $2q$. A reducible chain can use disjoint word orbits of lengths $2h_i$, where $h_i=2^k b_i$, $q=2^km$, and $b_i\mid m$ is odd. All words flip at $H=\operatorname{lcm}_i h_i$ since every quotient $H/h_i$ is odd. Hence $H=q$. Assign each maximal prime power dividing $m$ to a $b_i$ divisible by it. The product of assigned distinct odd prime powers is at least their sum when two or more are assigned. This proves

$$
 N_{\min}=2^{k+1}\begin{cases}
 1,& m=1,\\
 \sum_{p^a\parallel m}p^a,&m>1 .
 \end{cases}
$$

A disjoint union of cycles of lengths $2^{k+1}p^a$ attains it. Each half-block word permits both observed transitions away from multiples of its half-period. If the lag is not divisible by $q$, at least one cycle thus supplies both possibilities; a uniform distribution over all hidden states suffices. For $q=15$, the two periods 6 and 10 require 16 states. For dyadic $q$ even the endpoint condition alone requires $2q$. A demand for branching from each *hidden* start at an intermediate lag would instead contradict the deterministic-word result.

**Probability and continuous time.** In an arbitrary stationary, jointly defined binary trajectory, the event of a swap at lag $q$ is contained in the union of the $q$ single-step flip events. Perfect swap therefore gives a flip rate of at least $1/q$, attained by the half-block $2q$ clock. For $q\ge3$, the quantum sharp-preparation fine-step probability $\sin^2[\pi/(2q)]$ is below $1/q$: it is $1/4$ at $q=3$, and for all $q\ge3$, $q\sin^2[\pi/(2q)]<\pi^2/(4q)<1$. Exact support and exact probabilities have different implications. The union test presupposes a common event law with the same stationary coordinate conditionals. Reinitialization at each observation can alter those conditionals.

A real-time finite-state homogeneous Markov semigroup with a perfect swap at $T>0$ would supply a $2^k$-th root $P(T/2^k)$ for every $k$, contradicting the finite count. This argument does not assume continuity of the semigroup. For a conventional finite-rate generator, positive no-jump probability also precludes an exact swap. A deterministic phase translating continuously on a circle of circumference $2T$, with uniform phase and half-circle readout, has perfect swaps and the full intermediate support. It yields a small-time flip probability linear in time.

**Finite-root comparison.** Put $D=\operatorname{diag}(1,e^{i\pi/q})$. Two homogeneous degree-two layers $DH$ followed by $H$ give $HDH=e^{i\pi/(2q)}\exp[-i\pi X/(2q)]$ exactly; all their gains lie in $\mu_{2q}$. Alternating the layers via a two-position clock gives a single time-independent unitary step with stroboscopic reads every two carrier ticks. The alphabet depends on $q$; this construction does not provide arbitrary refinements in a single fixed alphabet.
