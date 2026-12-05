# Grounding the supplied independent review of B5

The supplied review concerns an eight-page draft. This comparison uses Z5's working revision 6a08925d. The independent script (SHA-256 bc6e444e8d1c66563b386dea0e3072289f2ba69a52d322159e57118b118afd09) ran in isolated Python with assertions enabled. All 36 output lines matched the supplied results (SHA-256 d86ec0e60781acc8b7b77f372febe2e2139582ff3a1e24efae5f8364e781f500) after newline normalization.

## Evidence and scope

The enumerator visits all reduced-row-echelon binary flux spaces, tests signed visit-difference coefficients pooled by final position, and stores same-vertex pairs as its partition key. At five steps it gives 2,825 spaces, 679 partitions across all spaces, 2,481 spaces with a merger and 52 successful spaces with a merger. Those 52 yield one partition. Another 344 spaces fully separate same-vertex histories and pass, giving 396 passing spaces and two passing partitions in total. Minimum widths are two and three respectively. The 76 zero-field-only cases exclude all-field successes. Through four steps there are no successful partial records. The one-bit zero-field invisibility counts at steps 3 through 6 are 0, 1, 1, 7. The script checks two combinatorial ingredients of the preservation theorem through step 12. The general theorem also needs the manuscript's argument. The supplied script does not run Lean, check seven-step width, or test a publication-priority claim.

For the five-step readout the two implementations agree on which paths merge at each vertex. With no further writes at zero field their six-step position numerators in increasing site order are (1,8,13,16,17,8,1) and (1,8,15,16,15,8,1), over 64. Their distances from binomial are 3/32 and 1/16; their mutual distance is 1/16. This is a direct counterexample to inferring identical continued dynamics from an identical fixed-horizon partition. The later-horizon construction in revision 3 deliberately adds writes. For an unbalanced launch the comparator in the resolved-law formula uses the same biased first split; at C=0 the differences vanish for every split.

## Edge phases and balanced coins

An independent [path-pair check](w5_edge_phase_audit.py) assigns a different formal phase to every directed spacetime edge. For both register widths the four merged pairs have the same edge difference up to reversal: the route from the origin via +1 back to the origin at ticks 3 and 4 versus the route via −1. At each of the two affected end vertices the two Hadamard sign products are opposite. The sum is therefore zero for every assignment of scalar edge phases, including time-dependent site potentials. This proves the five-step vertex claim for the stipulated balanced basis launch.

Every two-by-two unitary with four entries of modulus 1/√2 factors into a row phase, the fixed real Hadamard, and a column phase: remove phases from the first row and first column and orthogonality fixes the remaining negative sign in the Hadamard convention. For coins depending on tick and site, the row phase attaches to the departing edge and the column phase to the arriving edge from the preceding tick. The residual initial column phase is common to the localized basis input. Thus the same edge-difference calculation proves the five-step extension for arbitrary such local balanced coins when the shift and computational-basis XOR writes stay fixed and register-independent. This argument does not extend the classification of all successful partitions to the enlarged model.

## Cyclic coins

For the separate zero-field architecture with M ≥ 1 cyclic Hadamard coins initially right, all histories have magnitude 2^(−t/2). Through t=M every direction is stored. At M+1 the last M directions and final position determine the omitted first direction. At t=M+2 consider site t−2. Each of the t paths has exactly one left step and positive amplitude: a negative factor would require the same coin to be left before and after its update. The two paths turning left at tick 1 or 2 leave identical all-right final coins. The other M paths each leave a different final coin left. Thus P(t−2)=(M+4)/2^(M+2), an excess of 2/2^(M+2). This supplies an all-M proof of the first departure for the stated cyclic architecture.

## Editorial and literature disposition

Revision 6a08925d already states the partition denominator and repository checks exist. Verify their packaging with the issued paper. Replace the abstract's “never acts back” with the operational condition that later walker operations are independent of register contents. A reversible XOR update can erase a previous tag distinction. The audit's proof sketches and related-work suggestions do not constitute journal peer review.

Montero already obtains binomial positions through coherent, engineered coins. The defensible comparison for B5 concerns a fixed Hadamard walk, allowed ancillary writes, all-static-field agreement and a finite partition classification. A targeted search leaves publication priority open. [Montero (2016)](https://doi.org/10.1103/PhysRevA.93.062316)

Halliwell gives context for probability sum rules for families of histories. B5 measures a single coarse-grained endpoint law. Luppi, Benedetti and Smirne examine sequential position measurements in continuous-time walks. Simply continuing W5 without measuring at step five compares two processes and establishes no violation of a multitime consistency condition. [Halliwell (1994 preprint, 1995 publication)](https://arxiv.org/abs/gr-qc/9407040) and [Luppi et al. (2026)](https://journals.aps.org/pra/abstract/10.1103/11ty-bsfy)

The audit supports a finite quantum-to-classical counting result conditional on the coined quantum walk and Born readout. The origin of those givens remains outside the paper.
