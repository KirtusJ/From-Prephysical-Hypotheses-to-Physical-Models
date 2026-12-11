# Independent audit of the unrestricted seven-bit refutation

**Disposition.** The eleven-tick B5 terminal-vertex minimum is eight bits. I reproduced the unrestricted seven-bit contradiction with a second Boolean encoding and checked its proof. This audit concerns a sharp positive-rail launch, the balanced Hadamard coin, arbitrary static real site potentials, predetermined write-only XOR records, and a terminal read distinguishing both site and rail. [Primary certificate and reconstruction](spatial_layers/check_higher.py) · [Explicit eight-bit physical register](parity.md)

## From physical walks to Boolean clauses

GPT-6 supplied a Python enumeration using complete integer site-visit vectors. Its 16,690 terminal vertex rows and 5,144 earlier position rows agree with the repository reconstruction, including multiplicities. Together they give 16,812 distinct signed equations. The earlier **position** equations are necessary because summing the two last-tick child-rail probabilities gives the prior site probability. Their unnormalized signed rows sum to twice the parent row. The mask ordering is identical across the two clocks. [Full row comparison](compare_gpt6.py) · [Coefficient-wise marginal identity](marginal_rows.py)

All 45 plaquette fluxes remain free. A mask's kernel flag is one when its XOR image vanishes, so each signed row is a linear equality in Boolean flags. The seven selected plaquette masks have all 127 nonzero combinations certified forbidden. Their images in any passing seven-bit register therefore form a basis. A single invertible relabeling of the output bits makes that basis the seven coordinate units while preserving every kernel flag. This justifies the normalization even for a witness with no assumed symmetry. Independent verification of the input exclusions gave 14,049 previously certified masks and 15,408 after conditional-row propagation. The transfer uses ten-tick position exclusions. [Mask certificates and checked basis](spatial_layers/check_higher.py) · [Edge-write and encoding controls](spatial_layers/unrestricted_controls.py)

The primary encoding indicates a collision precisely when every computed output bit agrees with its anchored offset. Its compressed forbidden patterns each cover only offset values individually proved absent. It imposes every forbidden Boolean assignment on short residual rows. On long rows it requires at least one selected coefficient of the opposite sign for every selected coefficient. A true zero sum always meets this condition, even when coefficients have unequal magnitudes. Dropping the remaining magnitude constraints enlarges the search space, so a refutation still excludes all physical registers.

## Second encoding and controls

The independent encoder retains the original mask bit positions. It uses one clause per forbidden mask, constructs XOR expressions by splitting each ordered support in half, and assigns one Boolean flag per collision. On long rows it adds a further necessary implication when a single opposite coefficient is too small to compensate a selected term. The mask deductions and the seven-dimensional basis are shared with the primary proof. The Boolean translation and the resulting proof are separate. [Independent encoder](unrestricted_independent.py)

| Replay | Variables | Clauses | Outcome |
|---|---:|---:|---|
| Primary seven-bit formula | 143,251 | 702,649 | Upstream LRAT checker accepted |
| Independent seven-bit formula | 132,682 | 727,182 | CaDiCaL returned UNSAT and upstream LRAT checker accepted |
| Independent eight-bit formula | 147,858 | 814,057 | Explicit physical register satisfies every clause |

Erasing the eighth output bit of the known register leaves all seven normalized basis values intact and violates six clauses. Deleting the final empty-clause deduction from the primary LRAT proof gave exit status 1 and `c NOT VERIFIED` in the upstream checker. With only the two-height anchor proof and the resulting 11,689 exclusions, a bounded alternate trial exhausted 150,000 conflicts without deciding. The stronger seed used in the verified proof has replayable arithmetic and quotient certificates.

The independent solve used python-sat's CaDiCaL 1.9.5 backend. DRAT-trim verified the result and elaborated it to LRAT, retaining 25,277 lemmas and 1,137,922 resolution steps. The upstream C LRAT checker accepted the elaborated proof. The independently generated DIMACS SHA-256 was `cf11e21e9b5b37156d863646ea3a917c3edd5ea4c0673c9e4091aeab6eb93157`. That run's LRAT SHA-256 was `3e417b66f5d48cfebd2dd60a374ac2cda481dbbaf6db179f0e6677557b6c1a84`. [Primary work on checked clausal proof hints](https://arxiv.org/abs/1612.02353)

## Replay

From this directory, ordinary unoptimized Python regenerates the alternate formula, checks its digest, validates all prerequisite exclusions and evaluates the eight-bit physical control. Add `--tuple-source PATH/TO/neon_audit_replay.py` to use the hash-checked supplied GPT-6 program. With python-sat installed, the following commands generate and independently check a fresh alternate proof. [Upstream proof tools](https://github.com/marijnheule/drat-trim)

```sh
python -IB unrestricted_independent.py
python -B unrestricted_independent.py --solve --emit replay
drat-trim replay/alternate.cnf replay/alternate.drat -L replay/alternate.lrat
lrat-check replay/alternate.cnf replay/alternate.lrat
```
