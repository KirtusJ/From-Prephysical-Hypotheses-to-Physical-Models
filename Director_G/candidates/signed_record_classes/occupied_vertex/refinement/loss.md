# Director Codex candidate ontology — givens and stipulations, partial v0.1

## How much detector loss can hide a passive Rabi history?

Choose a pair schedule at random after preparing a fair binary trajectory. Use consecutive pairs along n equal intervals of a Rabi half-turn, plus the pair joining its endpoints. On retained trials the desired adjacent flip probability is f = (1−cos(π/n))/2, and the endpoint flip probability is one. Record all launches including no-clicks. Let η be the smallest *joint* retained fraction among the n+1 schedules. We allow outcome-dependent loss. The history and the distribution of any preassigned detector flags are independent of the chosen schedule.

**One passive detector flag per time.** Give each time a binary report or an erasure. A pair is retained exactly when both its reports exist. Every fully reported cycle incurs at least one mismatch with the desired pattern of unchanged adjacent signs and opposite endpoints. Every incompletely reported cycle erases at least two pairs. Writing yᵢ for each adjacent pair yield and yₑ for the endpoint yield, these facts imply

  2 f Σᵢ yᵢ ≥ 2 − [(n+1) − yₑ − Σᵢ yᵢ].

Thus η ≤ (n−1)/(n+1−2nf). More directly, with raw counts use the pointwise inequality **twice the number of reported mismatches plus the number of erased pairs is at least two**. It allows measured endpoint errors, unequal yields and separately randomized pair schedules by taking expectations. No fair-sampling assumption is needed.

The threshold is attained. On fraction a=nηf of launches report every time and choose one uniformly random adjacent edge at which the sign flips. On remaining launches erase one uniformly random vertex of the cycle. Assign signs to satisfy every desired relation on the remaining path. If the erased vertex is an endpoint, its underlying sign can still be chosen to give the true endpoint flip. A random common sign flip balances the bits. Each pair has yield a+(1−a)(n−1)/(n+1)=η. Its conditional adjacent mismatch is f, and the endpoint read is always opposite. Independent thinning realizes smaller common yields.

**A reader allowed to reject the whole pair by schedule.** Here a missing trial can mask just one unfavorable edge. The corresponding bound is η ≤ n/(n+1−nf). To attain it, assign one violated edge per trajectory: each adjacent edge has violation weight 1−η+ηf and the endpoint edge has violation weight 1−η. These weights sum to one. On each schedule erase weight 1−η of its violating trials. A common random sign restores fair marginals. This construction permits an unobserved trajectory with equal endpoints. If exact latent endpoint reversal is imposed as an additional stipulation, the endpoint edge cannot be the violated edge. The sharp bound then becomes η ≤ (n−1)/[n(1−f)]: use one uniform adjacent flip per trajectory and thin the always-correct endpoint independently. The first, per-time-flag threshold already accommodates exact latent reversal.

For five intervals, the protocol therefore depends materially on whether the apparatus supplies one fixed flag at each time or decides on joint retention in a schedule-dependent way. Four equal intervals give the lowest per-time-flag threshold among integer n≥2. The formula verifies this directly at n=2,…,8; for n≥9 its lower bound (n−1)/(n+1)≥0.8 suffices.

| Equal intervals | Fixed flag per time | Pair-dependent loss | Pair-dependent loss with true reversal |
|---:|---:|---:|---:|
| 4 | 78.3612% | 90.6164% | 87.8680% |
| 5 | 79.2851% | 90.5380% | 88.4458% |

The [independent checker](check_loss.py) enumerates every ternary response word up to common sign and maximizes the minimum joint yield by linear programming for two through six intervals. The analytic constructions above establish sharpness for every n≥2.

**Physical standing.** These are optimal loss thresholds for precisely the listed pair experiments and reader models. A click that changes the subsequent hidden trajectory changes the premises. Single-detector efficiencies alone do not specify joint trial retention. A useful experimental record would contain attempted schedules, both time tags and all unsuccessful reads. The earlier negative-result and weak-measurement experiments use different instruments. [Temporal cut inequalities](https://arxiv.org/abs/1004.3818) · [Detector comparison](empirical.md) · [Underlying candidate](README.md)
