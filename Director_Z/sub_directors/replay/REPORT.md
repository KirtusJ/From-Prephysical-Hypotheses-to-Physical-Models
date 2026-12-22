# Replay of the programs filed under Z5_Gram_Records

Completes the task in `Director_Z/sub_directors/replay/TASK.md`. The first attempt stopped at a usage limit on 11 December 2026 after its harness and two batches (branch `claude/sd-replay`). Run on 22 December 2026 against `claude/laughing-dijkstra-2yz3ud` at `43179cf`.

**Control:** the SHA-256 of "abc" begins ba7816bf, as expected. An altered result was reported as different.

## Totals

| Programs | Count |
|---|---|
| Found | 59 |
| Run | 59 |
| Every result byte-identical | 50 |
| Differing only in run time or folder path | 6 |
| No committed result to compare | 3 |
| Differing in content | 0 |
| Failed (unexpected exit code) | 0 |
| Not run | 0 |

## Findings

1. **Eight programs do not run from a clone as filed** (marked * below). Five write to absolute scratch paths that a clone does not have, and three read a `text/` folder that was not committed. Tried as filed, all eight exit 1 with FileNotFoundError. They reproduce once those folders exist. Seven of them also read the ANSWERS and MAP text of their day, which was restored from git (`4b305ef`, `8908d24`, `f086c5f`).
2. **Three programs end at a time limit, as their records say** (`attack_run1.py`, `chal.py`, `chal2.py`). Their partial outputs are identical to the committed partial files. Predicates they never reached stay undecided.
3. **`sorkin_v1_stopped.py`, stopped by its author without a result, finished here in 10.0 minutes, and its S3 fails.** S1 and S2 pass over 37,748,736 cases. S3 is a coverage check: some case should have all three pairs of events interfering, and none does. Its replacement, `sorkin_v2.py`, passes S1 to S3, and E8 in FUNCTION.md rests on that one, so E8 is unaffected. The failure is new and is not in the ledger. (Its record carries an empty "MIXED" label because there was nothing to compare.)
4. Identical does not mean every predicate passes. Failed predicates kept in the committed results fail again in the same way.

## Limits

- The brief predates seven of the 59 programs. All were included, with `micro_review/new_statements_1/check.py`, which the first attempt had left out of scope.
- Python 3.13.18, sympy 1.14.0, numpy 2.5.3, python-flint 0.9.0. The Lean files in `network_clock/formal/` are proofs, not scripts, and were not checked.
- Same model family as the authors, so this shows reproducibility and is not independent review. No program was edited.

## Table

Digest: first 12 hex digits of the main result's SHA-256. Commands and full digests are in `records/tip_43179cf.jsonl` and `records/tip_43179cf_sorkin1.jsonl`; the driver is `replay_tip.py`.

| Program | Runs | Exit | Seconds | Digest | Compared with the committed result |
|---|---|---|---|---|---|
| `G4/challenger/attempt1/prog/ex8.py` | 1 | 0 | 2.63 | 2b7a33dfc5ce | identical |
| `G4/challenger/attempt1/prog/fam.py` | 2 | 0 | 14.33, 135.05 | 13c0a56cd93f; 86536ad6c09a | identical |
| `G4/challenger/attempt1/prog/t24.py` | 1 | 0 | 12.69 | ad9ddaa761b5 | identical |
| `G4/d8_clocked_intervention/programs/d8_check.py` | 1 | 0 | 139.83 | c584b76588a6 | identical |
| `G4/d8_clocked_intervention/programs/d8_exact_followup.py` | 1 | 0 | 97.19 | d584db4b5b00 | identical |
| `G4/f10_hidden_assignment/programs/f10.py` | 1 | 0 | 6.66 | d12dae104b45 | identical |
| `G4/f10_hidden_assignment/programs/f10_followup.py` | 1 | 0 | 6.41 | 25a04895a30c | identical |
| `G4/g6_agreement_bit_7634254537/programs/agreement.py` | 1 | 0 | 19.19 | e31142f72e42 | identical |
| `G4/g6_agreement_bit_7634254537/programs/xread.py` | 1 | 0 | 11.23 | 6eba69b212e9 | identical |
| `G4/g6_certificate_c550281/programs/recheck.py` | 1 | 0 | 2.84 | 1ff05dcc1d3e | identical |
| `G4/network_clock/REPLAY.py` | 1 | 0 | 82.11 | - | passes; its receipt differs only in times, paths, the Python version and the digests of the three outputs that carry times or paths |
| `G4/network_clock/fourth_root_literature/check_algebra.py` | 1 | 0 | 2.596 | af18be5a29af | identical |
| `G4/network_clock/fourth_root_literature/check_carrier_challenge.py` | 1 | 0 | 2.197 | 8199feac1812 | identical |
| `G4/network_clock/fourth_root_math/check_fourth_root_carrier.py` | 1 | 0 | 4.286 | 0979f0efec02 | only the recorded run time differs |
| `G4/network_clock/fourth_root_math/check_fourth_roots.py` | 1 | 0 | 23.252 | cf6fac77483e | identical |
| `G4/network_clock/network_builder/check_network_carrier.py` | 1 | 0 | 7.441 | 43e0340fe2ad | only the recorded run time differs |
| `G4/network_clock/network_builder/inputs/G6_check_network_gates.py` | 1 | 0 | 9.3 | - | no committed result to compare |
| `G4/network_clock/network_challenge/check_bound_algebra.py` | 1 | 0 | 2.853 | 9bc1fdc87dd4 | identical |
| `G4/network_clock/network_challenge/check_network.py` | 1 | 0 | 30.613 | e62c4d3aee08 | identical |
| `G4/network_clock/network_challenge/check_real_flag.py` | 1 | 0 | 2.441 | bad4a81d3df2 | identical |
| `G4/network_clock/network_challenge/compare_builder.py` | 1 | 0 | 2.328 | 3c02dfe7e8fd | only folder paths differ |
| `G4/network_clock/network_challenge/source_network_class2.py` | 1 | 0 | 30.11 | 7979c35d0d49 | identical |
| `G4/network_clock/network_challenge/source_network_exact.py` | 1 | 0 | 5.14 | 92b36382a0cd | identical |
| `G4/network_clock/recurrence/check_recurrence.py` | 1 | 0 | 3.953 | d5ee039310f0 | identical |
| `G4/o13_galois_rival/programs/galois.py` | 1 | 0 | 22.89 | e9a2ddcdd7cf | identical |
| `G4/o13_galois_rival/programs/galois_followup.py` | 1 | 0 | 7.35 | 9db434efa3bb | identical |
| `G4/programs/clocked_network.py` | 1 | 0 | 3.38 | 48bb203b68eb | identical |
| `G4/programs/closure.py` | 1 | 0 | 36.3 | f2c3eab2168e | identical |
| `G4/programs/imag_read.py` | 1 | 0 | 4.28 | 40ffb84b93b1 | identical |
| `G4/programs/imag_read_followup.py` | 1 | 0 | 2.53 | 10e0a0e6c4e8 | identical |
| `G4/programs/network_T.py` | 1 | 0 | 4.74 | 60577a0d5ed5 | identical |
| `G4/programs/network_T_v2.py` | 1 | 0 | 5.06 | 7632341603e7 | identical |
| `G4/programs/network_class.py` | 1 | 0 | 15.89 | c72ed1d1ff6e | identical |
| `G4/programs/network_class2.py` | 4 | 0 | 2.73, 3.85, 5.65, 41.09 | a1a95bcf5187; 44733284a8ec; fc9c899b88d5; 7979c35d0d49 | identical |
| `G4/programs/network_exact.py` | 1 | 0 | 3.28 | 92b36382a0cd | identical |
| `G4/programs/network_exact_followup.py` | 1 | 0 | 2.73 | 6b28cff422e1 | identical |
| `G4/programs/network_rot.py` | 1 | 0 | 15.64 | 4c6895ad5165 | identical |
| `G4/programs/sequence_bisectors.py` | 1 | 0 | 15.25 | 2800dcbe31ae | identical |
| `G4/readback_challenge4_builder3/builder_whole_3/prog/f10.py` | 1 | 0 | 11.12 | 928c18f9e913 | identical |
| `G4/readback_challenge4_builder3/builder_whole_3/prog/f10b.py` | 1 | 0 | 3.13 | 9771119fa570 | identical |
| `G4/readback_challenge4_builder3/challenger_whole_4/prog/attack.py` | 1 | 0 | 55.15 | b916c348f3ce | identical * |
| `builder_whole/attempt1/d8_check.py` | 1 | 0 | 240.22 | 13f93aec23e3 | identical |
| `builder_whole/attempt1/d8_followup.py` | 1 | 0 | 0.06 | 8cc0395106fd | identical |
| `builder_whole/attempt2/prog/closure_AB.py` | 1 | 0 | 2.13 | cfdcb5b6eaad | only the output path on line 1 differs |
| `builder_whole/attempt2/prog/closure_iff.py` | 1 | 0 | 12.25 | e4f26867c5b5 | only the output path on line 1 differs |
| `challenger_whole/attempt1/chk.py` | 1 | 0 | 54.21 | 15df1cfd6c65 | identical |
| `challenger_whole/attempt2/prog/attack.py` | 1 | 0 | 69.73 | a9c9e72ba7e4 | identical * |
| `challenger_whole/attempt2/prog/attack_run1.py` | 1 | 124 (timeout, as recorded) | 500.01 | d3a194c46cad | identical * |
| `challenger_whole/attempt2/prog/followup.py` | 1 | 0 | 288.54 | f26365da8d33 | identical * |
| `challenger_whole/attempt3/chal.py` | 1 | 124 (timeout, as recorded) | 170.0 | 5c7f0d0fd0ea | identical * |
| `challenger_whole/attempt3/chal2.py` | 1 | 124 (timeout, as recorded) | 115.0 | 455e553d0656 | identical * |
| `challenger_whole/attempt3/chal3.py` | 1 | 0 | 3.23 | 9833c362cb9e | identical * |
| `challenger_whole/attempt4/programs/f1_f2_f3.py` | 1 | 0 | 37.43 | 07091604ec1f | identical |
| `challenger_whole/attempt4/programs/f6_f10.py` | 1 | 0 | 13.92 | 1e8966338061 | identical |
| `challenger_whole/attempt4/programs/f7_tally.py` | 1 | 0 | 2.52 | 863a5b37f2cf | identical |
| `challenger_whole/attempt4/programs/ring12.py` | 1 | 0 | 0.02 | - | no committed result to compare |
| `function/programs/sorkin_v1_stopped.py` | 1 | 0 | 599.64 | d734ad1dbe24 | no committed result to compare |
| `function/programs/sorkin_v2.py` | 1 | 0 | 38.98 | 2f5fbcd47954 | identical |
| `micro_review/new_statements_1/check.py` | 1 | 0 | 2.78 | c2a9a5e55bd2 | identical * |
