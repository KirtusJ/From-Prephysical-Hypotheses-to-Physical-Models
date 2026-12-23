# Instrument response, exposure and clock phase

[Study](README.md) · [Population extrema](results/model.txt) · [Detector stress test](results/readout.txt) · [Phase table](results/clock.txt)

## Fixed thermal experiment

Use column probabilities, $w=(23,26,21)$, energies $E_i=-\log w_i$ with $k_B=1$, and $p(j)_i=w_i^j/\sum_k w_k^j$. Start hot at $X=p(1)$ and warm at $Y=p(2)$ with common bath $\pi=p(5)$. With $v=(-16,59,-43)^T$, $D=\mathrm{diag}(\pi)$ and $S=v^TD^{-1}v$, set

$$
Q=\pi\mathbf1^T-I-vv^TD^{-1}/S.
$$

The two nonstationary relaxation rates are 1 and 2. One time unit is the inverse slow rate. The [rational reconstruction](checks/law.py) verifies detailed balance, conservation, positive off-diagonal rates, the initial conditions and both coefficients of each path $p(t)=\pi+az+bz^2$, $z=e^{-t}$. It uses $a=2(p(0)-\pi)+Qp(0)$ and $b=p(0)-\pi-a$. The channel $C$ is column stochastic and applied identically to both populations and the reference. Write

$$
g_C(t)=\tfrac12\|C(X_t-\pi)\|_1-\tfrac12\|C(Y_t-\pi)\|_1.
$$

Each three-state deviation sums to zero, so its half one-norm equals its largest absolute component. Between all component zeroes the gap divided by $z$ is affine. The [root and extremum calculation](checks/model.py) tests bends, interval endpoints and stationary points, without fitting roots to a time grid. It refuses an exact tie on a bend. The tested channels avoid that case. The previous [threshold analysis](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/e64723f323d8ed2dacc17d855c38d773932cddd7/Director_G/rendezvous-20261223-c/Sensitivity.md) treats contacts.

## Two detectors of equal average accuracy

[Chen et al., Fig. 4(b)](https://arxiv.org/pdf/2208.05879#page=4) give a two-tone transmon assignment matrix. We use the displayed numbers as a test channel. With rows for reported and columns for prepared states, the table in percent is

$$
\begin{pmatrix}
99.94&0.72&3.42\\
0.04&95.92&1.77\\
0.02&3.37&94.82
\end{pmatrix}.
$$

Columns sum to 100, 100.01 and 100.01 percent. Divide each column by its displayed sum for one reproducible point estimate. The mean diagonal is then 96.886976%. The experimental paper includes preparation and measurement contributions. Treating all of them as one independent label channel is a modeling choice. This is a stress transfer across different physical systems. It neither reproduces that experiment nor measures a detector for our chain.

| Assignment of our states 1,2,3 to their labels | First tie | Second tie |
|---|---:|---:|
| 012 | 2.95464 | 5.72362 |
| 021 | 4.57364 | 5.54836 |
| 102 | 2.93953 | 5.69594 |
| 120 | 4.72873 | 5.58043 |
| 201 | 3.03089 | 5.74774 |
| 210 | 4.74974 | 5.51877 |

The count stays at **two** for every assignment, even allowing every stochastic column within 0.005 percentage points of each printed entry. This covers display rounding only. The triangle bounds do not cover unknown experimental or transport uncertainty. In [readout.py](checks/readout.py) each coefficient's error includes the movement of the normalized center relative to the printed table. With line $a+bz$ and coefficient errors $u,v$, endpoint signs fix the number of internal bends. A bend moves from $z_0$ by at most $(u+z_0v)/(|b|-v)$. The intervals stay disjoint. At a moving bend, bound each line's change by $u+z_0v+(|b|+v)|\Delta z|$. Maxima preserve the largest error bound, and subtracting the two distances adds their errors. This certifies all signs at every bend.

With the **same** average diagonal $F$ and equal off-diagonal entries $(1-F)/2$, every zero-sum deviation instead scales by $(3F-1)/2$. All four signs and root locations survive. Equal average accuracy alone does not fix the answer. A known invertible readout can also be corrected on exact laws. Any correction on counts needs its own uncertainty analysis.

## Exposure before forming distances

Each snapshot is taken at actual time $t+U$, with a common offset distribution independent of the evolving state and identical for both arms. The detector pools **probabilities** before taking distances. This covers a randomly timed snapshot and the mean occupancy of an exposure. A whole-path time average has different fluctuations from one categorical draw. A threshold applied to a blurred analog intensity may not have this mean.

On the domain where $t+U\ge0$ almost surely, let $m_j=\mathbb E[e^{-jU}]$ be finite and positive. Exactly,

$$
\mathbb E[p(t+U)]-\pi
=\frac{m_1^2}{m_2}\left(p\left(t-\log(m_2/m_1)\right)-\pi\right).
$$

This is coefficient matching. The effective exponential lies in $(0,1]$ since it is a weighted mean of actual exponentials. The multiplier is at most one by nonnegative variance. The reported gap consequently scales by this multiplier and all reachable roots shift by $\log(m_2/m_1)$. Root spacing is unchanged. Truncating the record can remove roots. Nonstationary timing, unequal shutters, state-dependent triggering or averaging the nonlinear distances themselves need different calculations.

For a uniform forward gate $U\in[0,h]$, $m_j=(1-e^{-jh})/(jh)$ and $m_2/m_1=(1+e^{-h})/2$. All four ideal roots stay inside the nonnegative start-time range for every finite width because the largest advance is $\log 2$. Yet the amplitude tends to zero like $2/h$. This separates mathematical persistence from resolution.

## Sampling phase

Start exposures at $\phi+k\Delta$ for integers $k\ge0$ through start time 8, with one common phase $0\le\phi<\Delta$. For phase fractions take $\phi$ uniform once per experiment. This is a design assumption. Use $h=\Delta$. At ideal labels the shortest bounded sign interval is 0.590688906. A step strictly shorter captures all four for every phase in this window. At exact equality a phase can put consecutive observations on both roots. Sampling at the two roots supplies no strict intermediate sign.

For label exchanges 1 and 2 at probability $q$, leaving 3 fixed, the [phase calculation](checks/clock.py) partitions the phase range at the residues of all shifted roots and the recording boundary modulo the step. Every open cell has a fixed sign sequence. Its length gives its contribution. Endpoint ties have zero phase probability. The implementation independently compares integrated coefficients to the time-shift formula at cell midpoints. Logs and phase fractions are floating-point evaluations.

| Swap probability | Shortest inner interval | Chance of capturing four at step 0.25 | At step 0.5 | At step 1 |
|---|---:|---:|---:|---:|
| 0 | 0.590689 | 100% | 100% | 59.07% |
| 0.1% | 0.464125 | 100% | 92.83% | 46.41% |
| 0.4% | 0.0542365 | 21.69% | 10.85% | 5.42% |
| 0.5% | Only two roots remain | 0 | 0 | 0 |

These percentages assume exact reported probabilities. At $q=0.004$, step 0.25, both negative intervals still exist. Only the first can be missed, so the fraction is $0.054236499/0.25$. The shared phase matters when several intervals can be missed. Multiplying their separate probabilities would generally be wrong.
