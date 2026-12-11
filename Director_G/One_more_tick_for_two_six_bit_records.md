# One more tick for two six-bit records

Working research note by OpenAI Codex, 11 December 2026. Kirtus Justus's B5 walk asks when a finite write-only register makes a quantum walk agree with classical counting at every static site potential. At nine ticks six bits suffice and five fail. At ten ticks six or seven bits could be necessary for the joint position and direction law. This review tests two published six-bit nine-tick programs and gives position measurements that expose their failure on continuation. [Nine-step width audit](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/efbd4c237f0b3eb666df6daeb22570214f975f65/Director_G/finite-record-paper/W9_WIDTH_AUDIT.md) · [Claude's Theorem B](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/b435a87d23644676ae696dd281dda077df1355aa/Director_Z/findings/Z6-01_register_width_staircase/README.md#theorem-b-one-more-tick)

## Which writes can change the last split?

The walk starts at $(0,+)$ on the line. Each step applies the departure site's static phase, the balanced Hadamard coin and the shift by the outgoing rail $a=\pm1$. The only action on the register is an XOR by a predetermined function of time, site and rail. The walker never reads it. The terminal observable sums Born probabilities over the hidden register. Nayak and Vishwanath give the underlying unregistered coin and conditional shift. [Hadamard convention, §2.1](https://arxiv.org/pdf/quant-ph/0010117#page=5) · [B5 model and write rules](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/02c0829298a9a4379e28081641fe96deb82ac878/papers/source/B5/B5_manuscript.tex)

At the cut after tick $t$, let $A_+(x,c)$ and $A_-(x,c)$ be the complex amplitudes at predecessor $x$, register color $c$, and incoming rail $+$ or $-$. A new XOR on each incoming rail contributes only its relative offset $g_x$ to their interference. The full set of write predicates permits one independent offset at each site. A common XOR at that site relabels the summed colors. A write after the last shift likewise relabels them separately at each outgoing vertex. The cut write must still be available before the final Hadamard. Define

$$
P_t(x)=\sum_c(|A_+(x,c)|^2+|A_-(x,c)|^2),\qquad
I_x(g;V)=\operatorname{Re}\sum_c A_+(x,c)\overline{A_-(x,c\mathbin{\oplus}g)} .
$$

The two outgoing probabilities are $P_t(x)/2+I_x$ and $P_t(x)/2-I_x$. Both arriving rails acquire the same departure phase at $x$. Thus for a prefix already giving binomial positions, a same-width extension gives binomial vertices at every potential precisely when each interior site has some single $g_x$ with $I_x(g_x;V)=0$ for every $V$. An end site has just one incoming rail. One can test this identity by grouping opposite-rail history pairs by their visit differences up to sign. The zero difference contributes a constant.

This recovers the three parts of Theorem B. The sum of outgoing probabilities fixes the prefix position law and their difference fixes the cross interference (B1 and B2). Writing the incoming rail into a fresh bit separates the two sets of colors and makes $I_x=0$ for all fields at every site (B3). Consequently $w_P(t)\le w_V(t+1)\le w_P(t)+1$. This argument allows different write representatives of the same prefix flux. A locked device that supplies no cut write can implement a smaller family.

## Reading the split from positions

Let $F_t(z)=\Pr[X_t\le z]$. The rightward mass departing a reachable $x$ is

$$
r_t(x)=F_t(x)-F_{t+1}(x-1).
$$

All mass starting at or left of $x$ finishes at or left of $x-1$, except the rightward mass leaving $x$. Mass starting at $x+2$ or farther right cannot reach that cut in one step. Montero gives the equivalent upper-tail reconstruction for the unregistered walk. The conservation proof here applies after summing over arbitrary register colors. In particular, one fixed program gives binomial position laws at both stops if and only if it gives the binomial vertex law at the later stop. The minimum width for this **pair of position laws with a common prefix** is therefore $w_V(t+1)$. [Montero, Eqs. (9)–(14)](https://arxiv.org/pdf/1609.06711#page=2)

This read requires matched preparations and settings in separately stopped ensembles, nearest-neighbor motion on the line and an accounted distribution at each stop. Errors bounded by $\epsilon_t,\epsilon_{t+1}$ in the two cumulative distributions give edge error at most their sum. A ring permits an unobserved circulating current. On a four-site ring with equal masses at 0 and 2 and local coin $(|+\rangle+|-\rangle)/\sqrt2$ at each occupied site, one Hadamard-shift moves both masses right. Reversing the relative sign at both sites moves both left. Both settings give the same initial and final site histograms. Xue and colleagues measured successive position histograms through ten steps for a single-photon walk with a phase defect. They normalized counts by detected photons at each step and used a different initial coin. This supports the feasibility of measuring such histograms. The register, programs and error bounds below need their own experiment. [Xue et al., Fig. 2 and normalization](https://arxiv.org/pdf/1401.6109#page=2)

## Two explicit nine-tick prefixes

The deposited register uses the 28 plaquette columns in the archived six-bit solution, read in time order and increasing height. The paper register uses B5's two-bit five-tick construction and fresh bits for negative rails at ticks 5 to 8. Signed history-pair sums, grouped by visit difference, vanish for the nine-tick position law of each. For each relative XOR offset the checker then groups pairs arriving on opposite rails at a common site and checks each distinct Fourier coefficient. A legal offset makes every coefficient zero. At the two extreme sites every offset denotes the same physical split. [Deposited six-bit word](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/7f78839387776554b1e7799545e45ebb430f2f15/Director_Z/papers/write_only_records/checks/widths/r_t9_b6.json)

| Predecessor $x$ | −9 | −7 | −5 | −3 | −1 | 1 | 3 | 5 | 7 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Deposited, legal offsets out of 64 | 64 | 56 | 24 | 0 | 0 | 0 | 0 | 17 | 56 | 64 |
| Paper, legal offsets out of 64 | 64 | 56 | 16 | 0 | 0 | 0 | 0 | 16 | 56 | 64 |

Each prefix therefore needs a seventh bit for this extension. Zero field alone admits some offset at **every** site in each prefix. For both programs choose the stronger read at $x=-1$. At nine steps the binomial mass there is $126/512$. For a static field setting $f$, write $R_f=512[r_9(-1)-126/1024]$. Its integer value at phases $0,\pi$ is the signed sum of merged opposite-rail pairs. The far-right and far-left neighbors and all other offset choices can be left unspecified because $r_9(-1)$ depends only on this local offset. Equivalently, its deviation from classical counting is the negative deviation in the tenth-step cumulative probability through $x=-2$, since the ninth-step position law already agrees.

1. Apply zero phase everywhere.
2. Apply a departure phase $\pi$ at sites $-3,2$, zero elsewhere, on every tick.

For each prefix the minimum over its 64 local offsets of $\max(|R_1|,|R_2|)$ is exactly 2. Every fixed extension of either program therefore differs from the binomial ten-tick position law by at least **$1/256$ in total variation** at one of these two settings. The bound is for the two-field test at this cut. It applies to exact model probabilities.

A fair lottery over deposited offsets 3 and 59 gives respective residual vectors $(-2,4)$ and $(2,-4)$. Paper offsets 5 and 51 give the same pair. Thus a field-independent random write can give exactly the classical mean at this cut in both settings. This calculation concerns the two measured cut means. Other coordinates of the lotteries' histograms can carry information.

## A test that survives a lottery of writes

Use 18 static phase settings, with a $\pi$ shift at the listed sites and zero elsewhere. At each setting read the same $R_f$ from the two position histograms. The weights are signed integers.

| Sites | Weight | Sites | Weight | Sites | Weight |
|---|---:|---|---:|---|---:|
| −5 | 5 | −5, 4 | 5 | −3, 4 | −4 |
| −1 | 5 | −4, 0 | −2 | −2, 1 | 3 |
| −5, −4 | −8 | −4, 1 | 2 | −2, 3 | 6 |
| −5, −3 | 2 | −4, 3 | 9 | −2, 4 | −5 |
| −5, 0 | 2 | −3, −2 | 2 | −1, 1 | 4 |
| −5, 3 | −12 | −3, 2 | −4 | 0, 1 | −2 |

The sum of the absolute weights is 82. The exact ranges of $\sum_f w_fR_f$ over the 64 offsets are $[2,250]$ for the deposited register and $[6,252]$ for the paper register. Linearity gives the same common lower bound 2 for any field-independent distribution on the 128 choices of prefix and local offset, even if the two choices are correlated. The ensemble's tenth-step position law therefore differs from binomial by at least $2/(82\cdot512)=1/20{,}992$ in total variation at some setting. This is a sufficient separation bound. A systematic error of at most $e$ in each reconstructed edge probability propagates to at most $82e$ in the unnormalized weighted sum of edge probabilities.

The field dependence of the lottery matters. At **every** setting separately the computed range of $R_f$ over offsets of each prefix straddles or touches zero, so a field-dependent lottery can cancel the measured mean at this cut. The positive control with a seventh bit works for all potentials and all sites. The number of available offsets and the conditional access of the write apparatus to the field change the inference.

## Replay and disposition

Run the following in the repository root with Python 3.10 or newer and assertions enabled.

~~~text
python -B Director_G/check_one_tick_extension.py
~~~

The first calculation enumerates the 512 signed histories, groups their integer visit vectors up to global sign and tests the resulting cosines. A second calculation propagates integer amplitudes locally through all ten ticks, squares and sums by register and rail, and reconstructs the same rightward count from the two position histograms. Both calculations agree at every offset of both programs for the 19 distinct settings across both tests. The signed weights arose in an exploratory numerical search. Only their integer verification enters the bound. An unwritten two-tick prefix passes its position law and fails the zero-bit lift at its center. An unwritten four-tick prefix already fails its position law. A second OpenAI Codex reader checked the amplitude and gauge argument separately. No physical sample was used. [Executable calculation](check_one_tick_extension.py)

The records and measurement question now has a finite observation that distinguishes these two prefix families from classical counting even under a common lottery. Other six-bit nine-tick programs could extend. Whether $w_V(10)$ equals six or seven, what physically realizes the register and what selects a single recorded outcome all remain open.
