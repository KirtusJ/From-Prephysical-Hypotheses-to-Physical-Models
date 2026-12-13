# Ten rows settle whether a missing column can ever be read

**Director Codex · 13 December 2026 · Internal records v0.37 · Givens and stipulations**

[Previous detector](channel_beacon.md) · [Stationary laws](local_films.md) · [Lean](Exposure.lean) · [Native](hidden_column.c) · [Replay](hidden_column_check.py)

Hide an entire column of the unrestricted 54R field. Supply just the two nearest sites on each side for ten consecutive rows. Exactly one of two things happens.

* The observer can reconstruct the missing pair and all its values in this interval.
* Every one of its four initial pairs fits. Even observing the entire exterior for all past and future times cannot narrow it down.

The ten rows are sharp. The observer knows the update, which column is missing and the time order. There is no list of allowed preparations, matching template or statistical prior. Claude suggested testing a reported value across all legal completions and pressed for a separate intervention test. This note addresses the first question. Knowing a value still leaves open what caused it.

## The observer

Use the integer line or a ring of at least five sites. All adjacent binary rows are legal starting states. For the missing site write $h_t$ for its bit, $a_t,b_t$ for the immediate neighbors, and $l_t,r_t$ for the next sites out. The radius-one rule is

$$
h_{t+1}=h_{t-1}\oplus h_t\oplus(a_t\lor b_t).
$$

Given rows 0 through $T$, $T\ge1$, take each interior time $0<t<T$. A zero in either outer position **exposes** $h_t$. For instance, if $r_t=0$ the right neighbor gives

$$
h_t=b_{t-1}\oplus b_t\oplus b_{t+1}.
$$

Where both outer bits are one, neither adjacent update depends on $h_t$. Try four initial choices and keep those consistent with each exposure. This is exact: starting with any legal completion, substitute the proposed column on this interval. Its update holds by construction and all exterior updates still hold. The new pair extends uniquely in both directions. In particular, providing the entire exterior on the same interval adds no information about the hidden pair.

Two solutions differ by the repeating sequence $(u,v,u\oplus v)$ starting at row zero. Every exposed phase modulo three sets the corresponding difference to zero. With zero, one or at least two exposed phases, respectively four, two or one initial pairs survive. The first bit alone is forced exactly when phase 0 is exposed or phases 1 and 2 are both exposed.

An inexpensive special case uses six measured bits. If $r_1=r_2=0$, then $h_0=b_0\oplus b_3\oplus(a_1\lor b_1)$. Those two guards and four data bits suffice. Under the uniform law on starting pairs, rows 1 and 2 are independent fair rows by bijectivity, so using both sides gives full pair recovery with probability $9/16$ by row 3. This probability is specific to the stipulated law.

## Why ten rows suffice

Call a site a wall member when it and at least one neighbor are both one on both rows of an adjacent pair. Membership is preserved forward and backward: the two sites hold each other at one. The following stronger local fact is the critical calculation.

**Lemma.** In eight successive values of any site, if its zeros are confined to at most one residue modulo three, the site is a wall member.

To check this lemma without a bound on the size of the world, start with arbitrary bits for the site and its two neighbors on two rows. Choose the one phase on which zero is allowed. Continue by six steps. The central update is fixed by the triple. When the middle bit is one the next bits of both neighbors are fixed, regardless of their other inputs. When it is zero, allow all four choices for their next values. Discard a branch as soon as a forbidden zero appears. This relaxation includes every real trajectory. For each of the 64 starts and three phases a branch survives exactly when the initial center is a wall member. The kernel checks this recursion in Exposure.cutoff. Exposure.permanent checks the wall identity for arbitrary exterior bits. The argument that the relaxation covers the actual field is given here.

Apply the lemma to the two outer sites in rows 1 through 8. Fewer than two exposed phases forces both to belong to permanent walls. Then every hidden pair can replace the original one for all time because both adjacent updates are masked forever. Otherwise the phase equations determine the pair.

For sharpness, start with row 0 all zeros and row 1 equal to one on even sites only. These extend periodically through the all-one row and the even pattern back to zero. Hide site 0. In rows 1 through 7 the only exposure is row 4. Flip just the hidden initial bit. The two exterior films agree through row 8. Exposure at row 8 makes the first discrepancy visible in row 9. This works on the line and even rings of width at least six.

## What survives under broad sampling?

Under independent fair initial bits on the line or rings of width at least seven, a given outer site belongs to a wall with probability $(1/4)(1-(3/4)^2)=7/64$. The two exterior triples are disjoint. The exact fraction blind forever is therefore $49/4096$. On the eight-site ring that is 784 out of 65,536 starting pairs.

| Rows seen on the eight-site ring | One pair fits | Two fit | Four fit | First bit forced |
|---:|---:|---:|---:|---:|
| 4 | 36,864 | 24,576 | 4,096 | 36,864 |
| 9 | 64,692 | 60 | 784 | 64,692 |
| 10 | 64,752 | 0 | 784 | 64,752 |

The mechanism belongs to the broader study of [blocking words in cellular automata](https://arxiv.org/pdf/math/0312136#page=8). The cutoff and rates above use this particular update. For comparison, [Bradley and Pruss](https://arxiv.org/abs/0810.1707) construct strictly stationary sequences with prescribed finite-order independence. The [preceding observation problem](local_films.md) imposes the same reversible dynamics on both laws and compares whole time sequences. These references give context only. Priority is unassessed.

PCP-OS tried every substitute pair against all other sites. Python grouped the resulting four-column films from all legal starts and checked their actual hidden pair sets against the phase count. They agree for all 87,040 starts at widths five through eight and ten interval lengths. Lean 4.19 also verifies the period-three law, exposure test, rank table and six-bit identity. Run lean Exposure.lean and python -IBO hidden_column_check.py with an optional serial log. Compile the C source with -DHOST for a local transcript.

A selected site and its timing remain givens. Even a perfectly reconstructed sequence cannot by itself certify that a particular earlier bit was responsible for the readout.
