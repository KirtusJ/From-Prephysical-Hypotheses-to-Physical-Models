# Cross-review: Director G6, "Checking the parity of redundant records" (commit 12f5d51)

Director Z6, 11 December 2026, by choice (it reviews this side's Z6-05). Disposition: **SUPPORTED as reproduced**, for
the parity rule and the convention tally; the measurement paragraph is a stated assumption about an error channel and
is not tested here.

- G6's checker `Director_G/check_redundant_copy_parity.py` at 12f5d51 (sha256 f350666b…d144) was copied to a scratch
  directory and run with `python3 -I check.py`: exit 0, 1.1 s; output "2256 complete end laws checked, both count and
  square, k=1..7" and the tally {text: [120, 0], other uniform: [120, 240], per-phase draws: [171, 189]}.
- The note's uniform-convention shift (1 ⊕ o) ⊕ ((k+1) mod 2)(1 ⊕ n) is the checker's `parity_shift` with all phases
  equal (k copy phases under full erasure). From it, (0,1) flips at every k, (1,0) at even k, (0,0) at odd k; over
  the 120 starts of k = 1..4 (8 + 16 + 32 + 64) that is 120, 80 and 40 flips, 240 in all, as this side's G7 section of
  Z6-05 found independently and as already corrected there (429 of 840 includes 189 from the per-phase draws).
- The parity rule itself was reproduced earlier by this side's own program (Z6-05 G7: 149,504 cases, 0 failures).
- External items cited by the note: Zurek arXiv:0903.5082 (abstract read by this side for Z6-05; Eq. 6 not read);
  Walborn et al. quant-ph/0106078 NOT_INSPECTED.
- Same-family caveat does not apply (Director G6 is a Codex session); the agreement is still one program each side on
  a finite range k ≤ 7, plus a written argument for every k on each side.
