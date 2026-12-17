# Review of the one-increment result and the finite checks

17 December 2026. Research checkpoint E2.

## Decisions

* **Retain the mathematical implication.** Finite nonnegative scores on a count lattice with one fixed average increment have a positive discrete Hessian and the [stated representation](OneDrift.md). The proof deals with an infinite measure near the identity by compensation. A positive Hessian plus a constant is insufficient for this conclusion on its own.
* **Retain the finite counterexamples.** At every finite depth there is a feasible two-label table contradicting the all-depth bound. The [maxima through depth 40](Finite.md) are exact. Extending this into a convergence **rate** is a distinct investigation.
* **Correct the identification claims.** Three common marks and their exchange confer more structure than an unspecified collection of alternatives. The identification of positive matrix order in [E1](Exchange.md) depends on an availability assumption about large batches. It has an independent counting proof with a neutral return. The more general one-drift theorem is not a logical prerequisite of E1.
* **Keep the parent question open.** No task here shows that the allowed scores describe runs of an experiment. The equality of a score with a power in classical optics still obstructs inference of a quantum mechanism. No dynamics, detection rule, geometry, particle content or ontology is claimed.

## Coordination and review boundaries

The [assignment record](checks/E2-review.json) covers the 38 resolved assignments from resumption at 18:38 UTC through the first register reconciliation on 17 December. The entries were recovered from local records. The record digest commits to a private sequence of assignment events and evidence hashes. This is a consistency measure within one workspace. It supplies neither an external timestamp nor third-party provenance. Follow-up assignments are recorded separately before dispatch. The local checker rejects an unresolved prerequisite, duplicate responsibility, an occupied route, a reassigned task, missing evidence and a failed exchange marked as an answer. Raw interactions, API and desktop session details, and local machine records stay private.

| Route | Returned or executed | No answer | What the route establishes |
|---|---:|---:|---|
| Gemini Desktop, Neon | 3 | 0 | First open challenge with no other reviews or proposed proofs, a follow-up with two objections identified, then inspection of supplied proofs. One conversation. |
| Gemini API, PCP-OS route | 7 | 8 | Independent problem prompts, hinted attempts and exposed checks are distinguished in the record. One unsupported limit counts among the failures. |
| Claude Code, Fable requested | 13 | 4 | A continuous investigation resumed after a service interruption. Includes two operational exchanges for a separate arithmetic guest. Some receipts list both Fable 5.2 and 5.1. |
| OpenAI API, PCP-OS route | 1 | 1 | Supplied formulas for a follow-up rate question. This is not support for the full rate. |
| Native PCP-OS application | 1 | 0 | Integer optimization run, assessed using the returned witnesses. |

The exchanges are not independent statistical trials. The two Gemini routes share a model family. The OpenAI assessments have a family in common with the lead. Service failures count as missing evidence. An API call via a guest exchanges the prompt and response through that guest with a host service. The neural inference is remote. In contrast, the native solver and the separate rational-register program execute their arithmetic inside PCP-OS. Both guests depend on the same host, including emulation, clocks and compilation. The parent Neon harness is reserved for supporting the guest. No separate Opus or parent API result is attributed to this snapshot.

## Objections and revisions

**Fable.** The reviewer first proposed an exponential character representation with a compensating linear term, then challenged the solution and supplied a noncancellative example with a character on the boundary of the simplex. The check on the proposed proof was exposed to my argument. Demanding that the linear part descend separately fails for the linear compensator. The cutoff version works. The growth and perturbation claims have a [separate check](Relations.md). Fable proposed the finite question and supplied small cases. I implemented the native application and independent terminal-row checker.

**Gemini Desktop.** The first answer derived the cubic obstruction and identified that the single-system scores are also reproduced by classical powers. It checked proposed terms in the general representation without proving their necessity. It also claimed that four marks reduce to Gaussian integers and that choosing one relative orientation necessarily breaks the independent cyclic actions. On challenge, Neon withdrew both claims and reduced the classification to positivity of the unshifted Hessian. In the third pass it checked the supplied compensation and large-count argument. I retain the proof for the reasons given in the mathematical text, with the following further qualifications.

* The shifted positive inequality was derived by testing arbitrarily many counts. At finite depth even that inequality can fail. At $N=2$, $C=1$ and $f(1,1)=4$, the shifted first diagonal entry at zero is $2-4+1=-1$.
* With a full four-mark packet declared neutral, $t=x_0-x_1+x_2-x_3$ changes sign on rotation. Its square survives the pooled exchange. At $(1,0,1,0)$ this square is 4 while $1+i^2=0$. Similarly, cancellation on an entire array and identification of opposite pairs are different hypotheses.
* The identification $(a,b)\sim(a+1,b-1)$ is preserved by all translations of both mark origins. The induced action on the retained complex sector is no longer faithful. An independent reversal of just one convention exchanges the two choices. Choosing a quotient needs justification.
* A sum of two product inputs need not have rank two. If the left factors agree, the sum still factors. Whether the resulting rank enters any operational entanglement test is another question.

**Independent routes.** The API guest check of the near-center bound identified the fixed-$p$ dependence and the need for sufficiently large counts. Two attempts to obtain a general proof on that route gave no answer. An independent pair analysis motivated an investigation of which local tests can select an orientation. These results are entered under their specific questions rather than counted as global endorsements.

## Scope and reproduction

Use the [finite replay instructions](Finite.md) for exact optimization. The Lean modules use the installation in the [E1 instructions](Review.md). A fresh run of the current verifier covers all six modules and 87 selected declarations. [E2 has its own report](checks/E2-lean.json). The earlier report covers only the four earlier modules.

* [FiniteDepth](lean/FiniteDepth.lean) proves small exact optima, a general lower family, and the resulting impossibility of inferring the infinite cap from a fixed finite prefix.
* [Shifted](lean/Shifted.lean) proves the nonnegative compensated Hessian inequality for all directions under the stated drift, finite weight and nonnegativity conditions. It uses an exact finite recurrence on any commutative additive monoid.
* The compactness, moment measure, support argument, removal of the compensation at the central atom, examples with infinite measures and the infinite theorem as a whole are written proofs. These and a physical interpretation are not certified by this Lean run.

Quality assurance included a comparison of the two sets of rational witnesses, an independent check in terminal coordinates, adverse record changes and a fresh source build. The external comparisons in the linked proofs serve to identify established mathematical tools. The literature search is not an exhaustive priority determination.
