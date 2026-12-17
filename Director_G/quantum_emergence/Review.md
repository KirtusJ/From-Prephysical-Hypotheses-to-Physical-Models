# E1 review and reproduction

17 December 2026. First checkpoint on the resumed question. The parent question remains open. Mathematical statements have conditional scope.

## Decision and change of direction

The question was whether a prephysical proposal can give a quantitative law without installing that very law in the interpretation. The initial fixed-tag identity came too close to assuming a parallelogram law. I therefore examined weaker pooling and the resource assumptions required to turn it into a comparison. The most discriminating result is the difference between equality of all nonnegative evaluations and exact exchange. I retain both comparisons. Their dependence on which protocols a proposed observer can actually use remains a scientific question.

The early construction assumed neutrality of a whole mark triad and two scales. Only one scale is necessary under contextual neutrality. Conversely a drift rule at one scale without an additional hypothesis allows an exponential. Restricting the labels to two or permitting independent cyclic relabelings changes the answer. The common numbering of three marks and the high-copy comparison carry substantive explanatory cost. A finite battery of successful tests could be explained by a cubic perturbation.

The review separates a positive construction from an adverse test of a stronger assertion. The ACR Core and Mathematics, Science, Statistics and Quality Assurance references were checked against the local manifest. This working use of the Astra technique separates a fresh hostile reading from a targeted follow-up exposed to the proof. No randomized physical data were collected. The counting probabilities are parts of a proof. I stopped treating polynomial recognition as the whole task once an exact conversion test and a classical interpretation gave materially different answers. No blanket process certification follows.

## Reviewers, exposure and limitations

* OpenAI Codex proposed the comparisons, counted the powers, wrote the proofs, controls, code and interpretation, and assessed the objections. The initial pre-pause records are preserved as history with their original qualifications. None of the recorded working material establishes priority.
* Gemini 4 Neon proposed cuts, challenged their physical meaning and separately checked the fixed-polynomial sampling estimate. It sought a solution to the triangle problem without the proposed proof. Its random-walk argument required a qualification about asymmetric kernels. An initial two-scale request and an initial cost request returned no completed answer. After a hint to try a polynomial invariant it found the same strengthened cost. After seeing the conditional matrix representation it proposed a classical power response and a bipartite test. The suggestion that a Bell violation would uniquely select a quantum substrate is too strong.
* Claude Fable examined the tag and weight proposals, proposed the atomic tests and separately challenged generic catalytic conversions. A preliminary one-step generalization and a fresh broad counting challenge in the resumed session returned service errors. After reconnection, Fable wrote an exact guest test and checked the conditioning argument with its strategy disclosed. Only then did it see the return and second-scale polynomials and check that step. It found no gap there. Its suggested generalization to other positive polynomials is a proposal for further work. The client requested Fable 5.2. Some completion metadata listed both Fable 5.2 and 5.1. No finer attribution is made.
* Other OpenAI GPT-6.3 Astra consultations supplied controls O1–O3. They share the lead's model family. A second answer from a similar model or a second executable on the same host does not establish independent physical calibration. Distinct arguments, code and stated scopes are the useful evidence.
* The guest routing of a hosted model is distinct from computing locally on a CPU. Fable's particular arithmetic test was executed inside its own measured x86-64 UEFI PCP-OS guest. The parent checked the returned 18 registers by exact rational arithmetic. The result of interest is independently tested below by binomial summation. The guest and parent share the host, including timing, virtual devices, possible faults and the recording of evidence. No proof depends on trust in either environment. Lean ran on the host.

## Grounding

The [program register](../../candidates/sources/Stipulation_State_Register.csv) and [October checkpoint](../../candidates/sources/foundations/proto_dipole_boundary.json) identify earlier constraints and examples. Prior internal notes consulted include *The Prephysical Signal Hypotheses* pp. 1–3, *Susceptibility, relational circuits, and potential storage* p. 4, *Operational Distinguishability Without a Presupposed Physical Frequency* p. 2 and *From prephysical signals to fundamental forces* p. 8. They identify ambiguities of terms and tensor slots. They are not empirical evidence.

[Fritz, Theorem 6.18](https://arxiv.org/pdf/1504.03661#page=35) is a direct prior result for comparing conversions by functionals. The original calculation here uses the countable stack formulation and explicitly removes the borrowed helper when the unit can produce any token. [Sorkin on quantum measures](https://arxiv.org/abs/gr-qc/9401003) locates the hierarchy of additive identities. A third-difference identity on a monoid is algebraically related but has different inputs from a measure on disjoint histories. [Kubo on linear response](https://www.jstage.jst.go.jp/article/jpsj1946/12/6/12_6_570/_article/-char/en) provides a physical comparator involving actual perturbations, equilibrium and dynamics that E1 does not contain.

[Spreeuw's optical model](https://arxiv.org/abs/quant-ph/0009066) illustrates the reach and limits of classical mode analogies. [Brunner et al.](https://arxiv.org/abs/1303.2849) review Bell nonlocality. [Popescu and Rohrlich](https://arxiv.org/abs/quant-ph/9605004) examine stronger correlations under no signalling. These are external comparators, not a comprehensive prior-art or correction search.

## Replay

The linked verifier now also checks the E2 additions. To reproduce the original four-module report only, append `--only Recombine Residual TriadCost BothCosts` to the verifier command. [E2 scope](ReviewE2.md).

From this directory run the following checks using Python 3.10 or newer. Arithmetic uses integers and rational fractions. Lean 4.19.0 is paired with a previously built Mathlib checkout at commit c44e0c8ee63ca166450922a373c7409c5d26b00b. Supply the executable explicitly outside the Windows toolchain used here. Run the commands separately.

```text
python -IBO -X utf8 checks/records.py
python -IBO -X utf8 checks/controls.py
python -IBO -X utf8 checks/verify_lean.py /path/to/mathlib4 --lean /path/to/lean
```

* The E1 [record checks](checks/records.py) require agreement for 2,197 raw arrays and neutral additions, the stated local updates on an integer box, 5,626 finite-depth context and scale cases, and 45 weighted collision identities. Wrong direction, broken common orientation, missing scale, negative unrestricted extension and changed budget examples are checked. Counts concern defined finite sets, not independent trials.
* The [controls](checks/controls.py) verify 27 Boolean atom triples, 30 finite binomial sums, signed modes and a shared classical table. For the finite guest comparison, $S$ is the sum of $N$ centered increments with moments 2, 2, 6 and 10 of orders 2 to 5. Thus $\mathbb E S^4=6N+12N(N-1)$ and $\mathbb E S^5=10N+40N(N-1)$. Expanding $N^{-3}\mathbb E[S^3(1+S)^2]$ gives $64/N-40/N^2$.
* A clean [rebuild](checks/verify_lean.py) covered 18 selected declarations for Recombine, 10 for Residual, 12 for TriadCost and 11 for BothCosts. The [axiom report](checks/E1-lean.json) records source digests, compiler, dependencies and results. The pin checks the Mathlib revision, not the full build chain. The permitted reported dependencies are propext, Classical.choice and Quot.sound. The comparison theorem, counting lemma, empirical rate, physical claims and expressiveness of multi-system operations were **not** formalized at this checkpoint.
