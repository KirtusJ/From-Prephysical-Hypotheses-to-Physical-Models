# Fourth-root note: primary literature and scope audit

**Cutoff:** 11 December 2026. Source-aware review within the same model family as the parent. No claim to independent human replication, novelty or laboratory validation. Twelve exact algebra controls passed in `check_algebra.py`. The matrix/network construction is reviewed in a separate lane.

## Findings that should change the incoming note

1. **Real numbers plus ordinary Kronecker composition is an incomplete statement of the excluded class.** The March 2026 operational-independence construction retains real positive state/effect spaces and ordinary Kronecker composition. It permits joint source states that are non-product but invisible to separate source-local measurements. The product-source/preparation premise must therefore be stated separately from composition, alongside local measurements and setting independence. For the Renou comparison used here, sources may be conditionally product given a setting-independent shared classical variable.
2. **The literature is relevant but its existence is not a new closure of an ontological gate.** Current G6 text already names source independence and admissible real tensor composition as separate premises. Z6 explicitly leaves the real joint-source rival outside its exclusion. PR324's README and HANDOFF already include the October/November papers and a concrete shared-real-resource adverse control.
3. **Fourth-root universality has a primary source; the quoted eigenphase is not a proof of it.** The numerical eigenphase is correct, and the infinite-order statement has a short exact proof below. Universality requires a separate gate-set result. It also gives an approximation statement, not a finite exact attainment theorem or a minimal-depth result.
4. **The claimed threshold is sufficient, not minimal across root orders.** Neither a fourth-root witness nor the real second-root ceiling decides the third-root case. The alphabets are not a single nested chain: neither mu3 nor mu6 contains mu4. A table of achieved witnesses should not be labelled as a maximum or complete classification.
5. **The complex witness and the real comparator need different labels.** The fourth/eighth-root network uses a complex amplitude construction. A column labelled “Max T under real tensor composition” cannot simultaneously describe that witness and the real comparison bound without spelling out different state/effect classes.

## Primary sources and what they actually support

### Hoffreumon–Woods, March 2026

[arXiv:2603.19208v1](https://arxiv.org/html/2603.19208v1), first posted **19 March 2026**. Theorem 1 covers finite networks with operational source independence. Theorem 2 and Appendix C, especially Theorem C.1, extend the simulation to finite sequential/adaptive protocols while retaining the specified locality of operations. Proposition 3 and Eqs. (9)–(12) distinguish product-state and operational independence.

This is a broader allowed source class, not a counterexample satisfying the product-source premise of the Renou model. The statement does not independently establish that its proposed operational definition must govern every physical preparation. The operative statements and source-class construction were inspected; the full sixty-page proof was not independently reconstructed in this lane.

### October clarification and fermionic response

[Hoffreumon–Woods, arXiv:2610.03644v1](https://arxiv.org/html/2610.03644v1), posted **2 October 2026**, Sections 1–2 and Appendix A.3: the ability to prepare a product state is distinguished from certifying that a particular preparation was product. Their real construction uses non-product operationally independent states. It preserves setting independence; hidden cross-source structure is not by itself a correlation with future measurement choices.

[Moradi Kalarde, Xu and Renou, arXiv:2604.07425v2](https://arxiv.org/html/2604.07425v2), first posted **8 April**, revised **8 October 2026**. Section 1 distinguishes T1^R and T2^R: the latter retains the former's real state/effect spaces and enlarges the states designated independently preparable. Section 2, Eqs. (3)–(5), exhibits a fermionic parity-superselected state with factorized local statistics that cannot be prepared by the permitted local operations, even with classical communication. The authors explicitly do not challenge the mathematical simulation theorem. Their objection concerns using operational factorization as a general physical preparation principle.

These are different propositions. The simulation theorem and the challenge to a proposed physical postulate can both hold.

### November representation-local formulation

[Hoffreumon–Woods, arXiv:2504.02808v3](https://arxiv.org/pdf/2504.02808), submitted **20 November 2026** (PDF dated 23 November; originally posted 3 April 2025). Sections II, V and VI separate two constructions: change the composition rule while keeping positivity, or retain Kronecker composition while changing the positive-matrix representation requirement. The arXiv metadata describes this as a substantial revision accepted for PRL. It is a different paper from the March network theorem. Neither alternative satisfies every premise of the positive real product-source comparator simultaneously.

### Flag/quotient construction and the cited comment

[Barrios Hita et al., Physical Review Letters 136, 240202](https://journals.aps.org/prl/pdf/10.1103/4k13-sdjh), published **18 June 2026**. Equations (1)–(6) give the real flag representation; the subsequent composite-system construction replaces the unrestricted real tensor product with a quotient. In particular, Eq. (2) maps complex global phase to rotation of the flag, and Eq. (4) restricts allowed effects so that this rotation remains unobservable. This is an explicit representation construction, not evidence that a laboratory source has a particular hidden resource.

[S. C. Tiwari, arXiv:2607.28668v3](https://arxiv.org/pdf/2607.28668), first posted **25 July**, revised **12 September 2026**. The three-page comment objects to the interpretation of the flag construction and proposes a geometric-phase comparison. Its P2 example compares two different real representatives of phase-equivalent complex vectors. Those unequal vectors do not, by themselves, give unequal predictions for the effects permitted by the original construction; the exact reason is proved below. This lane found no journal publication metadata for the comment. It should be presented as a comment, not as an independently established failure of the representation theorem.

The web tool failed to open Tiwari's arXiv page/PDF, but direct HTTPS retrieval of the same primary arXiv URLs succeeded. The PDF SHA-256 is `567b7e3268edb0340bf509a7af8fcd6bafd959540b589c1119965cfa6566aab7`; dated v3 was read from its first page. Retrieval receipts are retained. Do not redistribute the full PDF as part of this audit's evidence bundle.

### Clifford+CS universality

[Glaudell, Ross and Taylor, arXiv:2001.05997v4](https://arxiv.org/pdf/2001.05997), revised **17 June 2021**, published in *npj Quantum Information* (2021), DOI [10.1038/s41534-021-00424-z](https://doi.org/10.1038/s41534-021-00424-z). Section 2 identifies `{H,S,CZ,CS}` as universal and distinguishes it from the non-universal Clifford subgroup `{H,S,CZ}`. CNOT and CZ are interconverted by target Hadamards, so Neon's equivalent gate list is supported. CS is the added non-Clifford gate; its entries being fourth roots does not make it Clifford.

This supports approximation of the desired finite analyzer unitaries using local fourth-root gates. Turning a selected sequence into one constant-degree homogeneous carrier still requires the explicit clock/padding construction and its source-cut check. Universality does not make one fixed finite carrier approximate every gate merely by changing the time.

## Exact algebra clarifications

### The quoted eigenphase is correct but proves less than universality

Let `U = ((H tensor H) CS)^2`, with `CS = diag(1,1,1,i)`. Exact calculation gives

`char_U(x) = (x - 1)^2 (x^2 - (3i/2)x - 1)`.

The nontrivial eigenvalues are `(sqrt(7) + 3i)/4` and `(-sqrt(7) + 3i)/4`; the first has argument `0.269946543837384114786219432294857... pi`.

For either such eigenvalue `mu`, `(mu - mu^(-1))/i = 3/2`. If `mu` were a root of unity, the left side would be an algebraic integer, while the rational number `3/2` is not. This proves that the corresponding eigenphase is an irrational multiple of pi. A single irrational rotation, however, can generate only a proper subgroup. The separate universality theorem is essential.

### Why Tiwari's displayed unequal vectors are not an observational counterexample

Write a real qubit as `psi = (c,s)` and let `R(alpha) = cos(alpha) I + sin(alpha) J`, with `J = [[0,-1],[1,0]]`. In data-first flag order,

`S(psi) = (c,0,s,0)`,

`S(exp(i alpha) psi) = (I tensor R(alpha)) S(psi)`.

Every permitted mapped effect has the form `T(O) = Re(O) tensor I + Im(O) tensor J`, so it commutes with `I tensor R(alpha)`. Thus both representatives have identical expectations for every permitted effect. Taking `alpha = phi/2` gives exactly the pair compared in P2. A direct flag-coordinate read can distinguish the representatives, but that read is specifically excluded by the original representation. This observation addresses that proposed counterexample only, not every possible issue concerning geometric phases or physical interpretation.

### Finite-read rationality and the meaning of an asymptotic maximum

For a finite homogeneous carrier with unnormalized gain matrix A, `A* A = d I`, integer degree d, sharp start j and finite time t, each amplitude is `z / d^(t/2)` with z in the integral ring generated by the gains.

For fourth roots, `z = a + bi` and `|z|^2 = a^2 + b^2` is an integer. For third/sixth roots, `z = a + b omega` and `|z|^2 = a^2 - ab + b^2` is an integer. Every vertex probability is therefore rational, as is any ordinary finite coarse-graining and the integer-coefficient score T. Conditioning on an event of nonzero rational probability also preserves rationality.

Consequently an exact finite `T = 6 sqrt(2)` is impossible in this sharp-start, finite-read mu3/mu4/mu6 setting. A sequence of fourth-root constructions may approach this value, supported by universality, so the corresponding statement is a **supremum**, not a finite attained maximum. This argument does not apply to externally supplied irrational source mixtures, arbitrary irrational read weights or infinite-time limits. It also does not exclude scores larger than 8 and does not decide any finite minimum depth.

## Existing repository scope is already more careful than the incoming attribution

- Pinned G6 `z6_comparison.md`, at the network interface paragraph, explicitly treats experimental source independence and admissible real tensor composition as separate premises.
- Z6 `G4/README.md`, network discussion, says the bound is used as reported, identifies the joint-source alternative, and disclaims minimality of its tested 24th-root family.
- PR324 `README.md` states the complete real comparator: positive real states/effects, ordinary tensor composition, local analyzers and conditionally product sources given setting-independent classical randomness. `HANDOFF.md` already lists the October and November primary papers.

The March theorem and June/September flag debate add useful source detail. They do not justify saying the directors or current continuation had omitted the entire composition/source issue.

## Limits of this lane

The exact 7.6605 numerical optimization certificate was not regenerated. Root-alphabet minimality, degree/depth optimality, and a complete mu3/mu6 classification remain outside the evidence. The full finite fourth-root network is checked by the separate algebra/construction lane; this memo neither assumes it from a two-tick local analyzer nor rejects it merely because an explicit bridge was absent in the quotation.
