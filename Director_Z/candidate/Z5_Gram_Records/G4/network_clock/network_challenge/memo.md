# ACR15 network challenge and primary-source review

**Review date:** 11 December 2026. **Character:** source-aware, within one model family, with a separate mathematical implementation and direct code challenge. No human replication, laboratory run, or independent external audit is claimed. This lane did not post repository comments.

## 1. What can concretely be said

### The finite network construction now has a fully specified witness

The builder's eighth-root carrier realizes all 288 probabilities of the ideal three-party, two-source distribution in Renou et al., Appendix E. The direct challenge of its global arc rule, local clocks, padding, source preparation, setting dependence, and terminal read found no material defect within the stated six-tick protocol. A separate Bell-projector calculation agrees exactly with every entry of its output table. Detailed reasoning is in `construction_challenge.md`; the comparison receipt is `builder_comparison.json`.

This is stronger evidence than verifying only its score. It permits the published **analytic Proposition 1** for the full ideal distribution as the primary exclusion of the real independent-source model. It does not require accepting the separate **numerical** 7.6605 bound as a freshly verified exact result.

The precise real competitor, displayed in Renou's Eq. (E1), is

\[
p(a,b,c|x,z)=\sum_\lambda p_\lambda\,
\operatorname{Tr}\!\left[
(\sigma_{AB_1}^{\lambda}\otimes\sigma_{B_2C}^{\lambda})
(A_{a|x}\otimes B_b\otimes C_{c|z})
\right].
\]

States and measurement effects in the real rival are real positive matrices; composition is the ordinary tensor product. Alice and Charlie effects are local and may depend on their own settings. Bob jointly measures his two systems. Sources are conditionally product given shared classical λ. λ and preparation cannot depend on the run's independently selected settings. Real local Naimark dilation permits a projective-measurement proof without restricting the general POVM class. Shared classical clocks and schedules are therefore not an excluded resource; a shared quantum reference between sources is a different resource.

The ideal experiment has two independent Bell sources, Alice observables Z,X,Y, Charlie's six Pauli bisectors, and a four-outcome Bell read at Bob. Each Bob outcome has probability 1/4. Under the source's **unnormalized** correlator convention,

\[
S^b_{xz}=\sum_{a,c}ac\,p(a,b,c|x,z),\qquad
T_b=3\sqrt2/2,\qquad T=\sum_b T_b=6\sqrt2.
\]

The sentence after source Eq. (E3) loosely calls S a conditional expectation, but its displayed definition uses joint probabilities. Its correct relation to a conditional correlation is S=P(b)E[ac|b,x,z]. Multiplying by P(b) again produces the wrong score. Both the challenger and builder retain all Bob outcomes and use the displayed definition.

**Source:** [Renou et al., arXiv:2101.10873v2](https://arxiv.org/pdf/2101.10873), Appendix E, Eqs. (E1)–(E3), Proposition 1; Appendix F, especially (F6)–(F7). The full operative proof was read. v2, posted 27 December 2021, explicitly records correction of analytic-proof typos.

### The pinned 24th-root witness score is exactly correct at matrix level

Starting from rotated independent Bell sources with outer rotations V_A=H and V_C=HT, Alice axes X,Z,Y, and the explicitly selected Charlie reads, the fresh calculation obtains

\[
T_{24}=3\sqrt2+2\sqrt3=\sqrt{30+12\sqrt6}
\approx 7.70674230225704.
\]

The six Charlie observables are (√3X−Y)/2, (√3X+Y)/2, (√3X+Y)/2, (√3X−Y)/2, Z, and −Y. The score exceeds 76605/10000 by an exact algebraic comparison. Each selected analyzer is also an exact maximizer for its setting among the finite supplied candidate axes. This confirms the explicit witness; it does not validate a search over all possible source families or a claim of global optimality. This lane checked the matrix witness separately from the new eighth-root carrier membership proof.

The source search uses floating rounding when deduplicating candidate rotations. That does not invalidate a concrete exactly rechecked witness; it would matter if one tried to infer an exhaustive optimality theorem from that search alone. The conservative analytic bounds developed below are too loose to exclude real models at this 24th-root witness's score. Its real-model separation therefore still relies on the published numerical threshold unless a stronger certificate is supplied. The new ideal carrier avoids that dependency because it realizes the entire distribution covered by Proposition 1.

**Repository pin:** Z6 G4 at `18400a70b5c2f58aa58d236be4c0bb00deb5e8ef`. Successful source-code retrievals and the failed guessed result path are recorded in `github_receipt.json`. Author code was read but not imported or executed by the fresh checker.

### The analytic exclusion has a safely checkable robustness case

Renou's Theorem 2 is an analytic sufficient criterion using both Bob weights and branch scores. For every b it asks that

\[
|P(b)-1/4|<\epsilon,
\qquad T_b>(6\sqrt2-\epsilon)P(b),
\]

with a sufficiently small common ε. The source reports a critical value near 7.18×10⁻⁵. This audit did not need to adopt that rounded root. Its exact rational majorants establish a more conservative case **ε=10⁻⁶** using the inspected Appendix G lemmas:

\[
f_1<9/40,\quad f_2<7/500,\quad f_1+f_2<239/1000<1.
\]

Here f₁ and f₂ are the bounds in (G31) and (G33). The calculation bounds √2 by 3/2 and its fourth root by 6/5, verifies the required positive overlap lower bound, and compares rational radicands exactly. This is a bounded use of the source's theorem and lemmas. It is not a total-score-only criterion or an experimental confidence interval.

### A separate conservative global bound was derived during this audit

The analytic appendix `analytic_network_bound.md` derives, for the same real Eq. (E1) model,

\[
T\le6\sqrt2-\frac1{476+387\sqrt2}
<6\sqrt2-\frac1{1100}.
\]

This very loose bound has an explicit positive gap and does not assume Bob weights near 1/4. It uses pairwise CHSH sum-of-squares identities, approximate anticommutation, and a decisive preparation consequence: the unconditional AC state is **real separable**, so the expectation of a product of two real antisymmetric local operators is zero. Near-ideal branch scores would force that same average near −1.

The parent reviewer separately re-derived the transport, sign, and averaging steps and found them sound under the named premises. Twelve exact polynomial/scalar checks in `bound_algebra.json` verify the finite identities and constants, with wrong-sign controls. Those computations do not replace the dimension-independent norm argument. This is a same-family challenged audit derivation, not a new literature theorem, a claim of mathematical priority, an optimal bound, or an externally certified proof. The published ideal-distribution proposition remains the simpler primary grounding for the construction.

## 2. What cannot be concluded from this evidence

**It does not refute every real formulation of quantum theory.** The exclusion concerns a particular composition and preparation model. Altered composition, enlarged source resources, or nonpositive represented state/effect matrices can change the comparison class. The October and November 2026 literature makes that qualification material, not merely philosophical.

**It does not certify independent physical preparation from factorized observed local statistics.** There is an elementary exact counterexample to that inference. Set J=[[0,−1],[1,0]] and

\[
\Omega=(I-J\otimes J)/4.
\]

This is a positive real trace-one state. It has the same expectation as I/4 for every product of real symmetric local effects, because each local trace with J vanishes. Nevertheless Tr[Ω(J⊗J)]=−1, whereas every real separable state gives zero. Thus locally factorized statistics can hide a shared real quantum resource. The checker verifies the whole local symmetric-effect span, not a sample. This example does not assert that any actual experiment has that hidden resource.

**It does not freshly certify the numerical 7.6605 real-model upper bound.** The source reports it from its moment SDP, Appendix H, with n_A=n_C=2, solved using MOSEK/YALMIP. The moment positivity and unconditional partial-transpose constraints were inspected. No exact rational dual certificate, interval certificate, or reproducible SDP run was supplied and verified here. The correct label is a published reported numerical bound whose derivation was inspected, not a failed bound and not an independently certified exact threshold.

**It does not establish empirical source independence, setting independence, a square-rule mechanism, or a physical tensor law.** These enter the construction and rival class explicitly. No laboratory observations were gathered in this pass. A source-independent complex construction does not prove that source independence is empirically identifiable against every possible real representation.

**It does not prove global optimization or carrier minimality.** The witness and all-clock unitarity proof establish existence. They do not optimize root order, degree, dimension, clock count, connectedness, or full-unitary recurrence. Off-schedule global vertices remain well-defined unitary dynamics; their network causal interpretation is not needed or established beyond the chosen six-tick experiment.

**Source-reading and model agreement do not constitute independent external verification.** The lane used a different exact implementation and an explicit challenge, but it remained source-aware and within the same model family. Authors overlap across several of the primary papers, so their count must not be treated as a count of independent experimental validations.

## 3. Recent literature and what it changes

The review used a recent-weeks window of **20 November–11 December 2026** and recent-months window of **11 September–11 December 2026**. Dates below are posting/revision dates, not crawl times. A substantial revision is distinguished from an originally new result.

| Primary work | Date and status checked | Relevant operative result | Boundary for this audit |
|---|---|---|---|
| Hoffreumon and Woods, *Clarifications on the Experimental Status of Real Quantum Theory*, [arXiv:2610.03644v1](https://arxiv.org/html/2610.03644v1) | First posted **2 October 2026**; preprint | Sections 2.1–2.5 and Appendix A distinguish product preparation from factorization of local observable statistics and give a larger real source class | The paper leaves the product-source mathematical separation intact. It does not exhibit an Eq. (E1) counterexample. Its broad empirical interpretation is not adopted from the title. |
| Moradi Kalarde, Xu and Renou, *Comment… On the compatibility of physical principles with information theory for fermions*, [arXiv:2604.07425v2](https://arxiv.org/html/2604.07425v2) | First posted 8 April; revised **8 October 2026**; preprint | Definitions 1–2 and Section 2 use a fermionic example to distinguish independent preparability from local statistical factorization | The authors expressly do not challenge the mathematical simulation. The disagreement concerns which physical composition/preparation premises should be imposed. |
| Hoffreumon and Woods, *The Locality of Quantum Theory Does Not Require Complex Numbers*, [arXiv:2504.02808v3](https://arxiv.org/pdf/2504.02808) | First posted 3 April 2025; substantial v3 posted **20 November 2026**; PRL acceptance recorded **17 November 2026**, DOI 10.1103/s5z8-5v7x | Section V, Definition 2 and Theorem 1 alter composition while retaining positive matrices. Section VI, Theorem 3 uses the ordinary Kronecker composition with some represented matrices outside positive semidefiniteness | Neither representation satisfies all the real Eq. (E1) premises at once. The retrieved PDF prints 23 November; that document date is distinct from its 20 November posting. No version-of-record publication date was inferred from acceptance. |
| Weilenmann, Gisin and Sekatski, *Partial independence suffices to rule out Real Quantum Theory experimentally*, [arXiv:2502.20102v2](https://arxiv.org/html/2502.20102v2) | Published **29 October 2025**, PRL 135, 180201; v2 **21 November 2025** | Sections IV–V and Eq. (8) exhibit real simulation using a shared entangled rebit reference; quantified restrictions on such resources matter | Older context, explicitly outside the 2026 recent window. A shared reference is not a free resource inside independent-source Eq. (E1). Its presence or absence in a laboratory is not settled by this review. |

The last three weeks therefore add a substantive revised representation result, not a fresh experimental validation of this carrier. The October exchange supplies directly relevant warnings about broad “real versus complex” language. The appropriate conclusion is a **separation under named preparation and composition premises**.

## Evidence accounting and access limits

The fresh matrix checker passed all 24 stated predicates on its first run. The separate exact table comparison passed for 288 entries. The algebra checker passed all twelve stated predicates on its first run. Execution outputs and empty error streams are retained. These are different pieces of evidence and should not be inflated into hundreds of independent proofs.

The source review read the original operative equations and proofs, including Renou Appendices E–H and relevant Appendix I restrictions. The arXiv v2 metadata records analytic-proof typo corrections. A bounded title/DOI correction search found no separate applicable notice; that is not an exhaustive guarantee that no correction exists.

Nature full HTML was unavailable and PMC returned a browser challenge; the review relies on the directly opened arXiv v2 and does not claim journal-version identity. Some versioned URLs for the recent PRL-accepted paper failed; the successful full primary PDF explicitly identifies v3. The accepted-page full PDF was unavailable, so acceptance metadata and arXiv text are kept distinct. These gaps and a guessed GitHub result-path 404 remain in the source ledger and retrieval receipts.

The files are ready for the parent synthesis and later external auditing. They do not change the scope of earlier finite-observability bounds: a valid N²−1 horizon may be nonoptimal, and a smaller sufficient count of distinct unitary eigenvalue ratios is not automatically a sharp necessary cutoff.
