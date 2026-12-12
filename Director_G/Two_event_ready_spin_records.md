# What two event-ready spin records establish

Working measurement note for *From Prephysical Hypotheses to Physical Models*, 11 December 2026. Hensen and colleagues tested a Bell inequality on electron spins in diamond at two stations 1.3 km apart. A third station registered optical detections used to identify eligible trials. Their two data releases let us check one distinction that matters to the program’s proposed four-coin readout. A failed preparation and a dark terminal spin read have different operational meanings. We decoded the deposited rows using the authors’ fixed rules. The experiment and its Bell violations are the Delft team’s results. [First study](https://doi.org/10.1038/nature15759) · [Second study](https://doi.org/10.1038/srep30289) · [Four-coin selection example](What_the_four_coin_readout_can_establish.md)

## From candidate events to outcomes

Each released row records two optical clicks within a broad initial time window. The study’s narrower, detector-specific arrival windows and herald type determine the first cut. The decoder next checks for prior invalid markers and clicks in the local excitation windows. Among eligible trials, a local spin-readout click in the interval (10,620, 14,320] ns after the local sync pulse counts as bright. Absence of such a click counts as dark. Optical windows in the deposit are expressed in picoseconds relative to the central sync. The clock domains have different reference points. [First study’s Supplementary Information, §§E, J–K](https://static-content.springer.com/esm/art%3A10.1038%2Fnature15759/MediaObjects/41586_2015_BFnature15759_MOESM113_ESM.pdf)

| Fixed selection or score | First experiment | Second experiment |
|---|---:|---:|
| Deposited two-click candidate rows | 4,746 | 3,918 |
| Pass central windows and herald type | 361 | 446 |
| Also pass prior-marker check | 248 | 302 |
| Also pass excitation check; eligible Bell trials | 245 | 300 |
| Wins with every eligible outcome | 196 | 237 |
| Eligible trials with at least one dark spin read | 163 | 210 |
| Wins / retained if both spin reads must be bright | 78/82 | 85/90 |

The last row is a deliberately incorrect rule. It selects on the two final outcomes and discards most of the valid trials. Returning dark spin reads to the Bell game restores the published win counts.

In the first experiment the two clicks had to be in different central detector channels. Channel 0 and 1 windows began at 5,426,350 and 5,425,700 ps, respectively, and lasted 52,450 ps. In both experiments the second window began 250,000 ps after its channel’s first-window start. The second experiment used 50,000 ps nominal windows beginning at 5,426,000 and 5,425,100 ps. The team advanced the channel-0 start by 700 ps after replacing that detector. It also retained same-channel heralds when the second click arrived within a shorter window of 4,000 or 2,500 ps depending on the channel. The changed settings and two hardware periods are documented in the second release. [Second study, apparatus changes and Fig. 2](https://arxiv.org/pdf/1603.05705#page=2)

## Two herald types, two scoring rules

Let the setting bits be $a,b$, and let $x,y$ be 1 for a bright spin readout and 0 for dark. A win requires $x\oplus y = a(b\oplus h)$, where $h=0$ for different central channels and $h=1$ for the same channel. The second run gives 179/228 for the first herald type and 58/72 for the second. Using the first scoring rule for both gives only 213/300.

The reconstructed CHSH values are 2.42249987 for run 1 and 2.34643052 for run 2. The latter is the count-weighted mean of the two herald types’ CHSH values, 2.30895470 and 2.46510394. Under ideal fresh uniform inputs the binomial upper tails for the *numbers of wins* at the local cap of 3/4 are 0.039078 and 0.060575. The authors’ deposited code instead uses the conservative bound $3/4+3(\tau+\tau^2)$, with $\tau=1.08\times10^{-5}$. This gives 0.039175 and 0.060728. A bound on the conditional win chance permits the fixed-trial-count tail even if the devices remember earlier trials. The input-predictability assumption requires a separate physical justification.

The second paper reports 0.029 under its conventional Gaussian analysis and 0.061 in its memory-allowing analysis of that run. For the two experiments together the authors reported 0.017 when combining independent test results with Fisher’s method, and 0.008 when treating all 545 events as one test. They discuss the interpretive difference and the loss of a global significance claim if a window is chosen after inspecting many alternatives. [Second study, pp. 3–5](https://arxiv.org/pdf/1603.05705#page=3)

## What the physical timing contributes

The first study’s Supplement §K places the central-window event spacelike to **both** setting choices and the two ancillary eligibility checks in their past light cones. Thus the idealized local explanation cannot use either setting to decide which trials enter through those channels. The required statement is causal: a central event need not occur earlier than both choices in every frame. The argument still requires the stated physical timing and input-independence assumptions. Finite histograms of accepted settings alone cannot establish either assumption. [Spacetime diagram, Fig. 2](https://arxiv.org/pdf/1508.05949#page=4) · [Supplement §§K, N](https://static-content.springer.com/esm/art%3A10.1038%2Fnature15759/MediaObjects/41586_2015_BFnature15759_MOESM113_ESM.pdf)

This result concerns the ensemble of spins conditional on a qualifying event. The archived rows cover broad two-click candidates; a fraction with that denominator does not give the success rate over all source launches. The two sites measured electron spins. There is no record here of the program’s four-walker source, programmable rail masks, hidden detector modes or loss during the proposed readout. The comparison provides a concrete example of counting every eligible terminal outcome and physically restricting the information available to a herald. It supplies no empirical bound on hidden selection in the proposed apparatus.

## How much setting-dependent selection could hide a losing trial?

Consider a counterfactual apparatus with fresh uniform independent settings even conditional on the past and pre-setting hidden variables. Include any herald-type label that fixes the scoring game among those variables. Fix a history of attempts, a mean acceptance probability $q>0$, and a sensitivity radius $0\le r\le1$ with $q(1+r)\le1$. For every hidden mode and current setting pair suppose the acceptance probability lies in $[q(1-r),q(1+r)]$; its average over modes and settings at this history is $q$. Give the local devices arbitrary response bits and memory.

A deterministic local response loses on at least one of the four setting pairs. Absorb any response randomness into the hidden mode. The probability of losing **and** being retained, conditional on the past, is at least $q(1-r)/4$. Dividing by $q$ gives the sharp ceiling $(3+r)/4$ for the win probability of a retained trial. The bound applies over histories of repeated attempts up to the next accepted trial, provided the stated conditions keep holding and sampling continues until the fixed number of accepted trials is reached with probability one. Repeated conditioning therefore bounds its fixed-count score tail by the binomial tail at that ceiling.

Attainment requires only Alice’s setting to influence retention. Choose uniformly among four local strategies, one losing at each possible input pair. At Alice’s setting that contains the strategy’s losing cell retain with probability $q(1-r)$, and at her other setting use $q(1+r)$. Every input pair still has mean acceptance $q$. Each strategy loses on a quarter of preselection attempts and its sole losing cell always takes the lower rate. The checker enumerates the local strategies for each herald-type game and tests both endpoints and an interior radius. It makes no use of a fit to the sixteen spin outcome counts.

| Observed wins / fixed retained trials | Upper-tail probability at $r=0$ | Smallest $r$ for which this tail reaches 0.05 |
|---|---:|---:|
| 196 / 245 | 0.039078 | 0.01315680–0.01315681 |
| 237 / 300 | 0.060575 | 0, already above 0.05 |
| 433 / 545, if treated as one fixed-count test | 0.008407 | 0.05578686–0.05578687 |

The bounds use exact rational binomial tails on a grid of width $10^{-8}$. They apply to fresh uniform settings in this hypothetical filter model. They do not estimate unfairness in the Delft apparatus or combine an RNG predictability allowance with $r$. The central Delft herald was spacelike to Alice’s setting, precisely the dependence exploited by the example. These calculations show why a check of setting frequencies alone and the experiment’s spacetime argument have different evidential force.

## Reproduce the counts

Download the original ZIP from each dataset and keep its contents unchanged. The script requires Python 3 with assertions enabled and the standard library. Its arguments name the first and second releases, in that order. It checks the source bytes, four selection counts per experiment, each reconstructed CHSH value, the state-dependent wins and the outcome-drop control. It also prints all setting-by-outcome tables. Settings are ordered 00, 01, 10, 11. Outcome columns are bright/bright, bright/dark, dark/bright, dark/dark. [Decoder](check_delft_heralds.py)

~~~text
python -B Director_G/check_delft_heralds.py path/to/first/data.zip path/to/second/data.zip
~~~

| Release | Exact SHA-256 of the ZIP |
|---|---|
| [First dataset](https://doi.org/10.4121/uuid:6e19e9b2-4a2d-40b5-8dd3-a660bf3c0a31) · [Download](https://data.4tu.nl/file/e8cf2991-3153-48ad-b67d-dfd7d7d97fd3/289c4850-6ed5-45a3-8b19-de8671f873a8) | `c28eb0f075759aef620a0b2e00a70fd675ce712bc8214d11c103f5a3d29492c0` |
| [Second dataset](https://doi.org/10.4121/uuid:53644d31-d862-4f9f-9ad2-0b571874b829) · [Download](https://data.4tu.nl/file/86781ed5-3d14-4ac1-89a9-5e5cddecd748/3ef090cd-4426-48e7-8e77-44d545491667) | `876967e1cbe402b775d25392b773386325499b2343b18bf401d1825f2008a176` |
