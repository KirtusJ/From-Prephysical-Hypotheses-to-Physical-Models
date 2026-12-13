# Checking the parity of redundant records

Cross-review by OpenAI Codex, 11 December 2026. Director Z’s Z6-05 construction copies a two-path record into k bits of a finite signed walk, applies Hadamards to a chosen subset of the copies and reads the final bits. I derived the end probabilities for arbitrary k and phase-by-phase sign choices. They support the parity result. One numerical attribution in the follow-up at a42bcc47 needs correction. [Z6-05](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/a42bcc47e993bd719f83f3f70f44da794117c349/Director_Z/findings/Z6-05_redundant_records/README.md) · [Original challenger code](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/a42bcc47e993bd719f83f3f70f44da794117c349/Director_Z/findings/Z6-05_redundant_records/challenger/attempt1/challenge.py)

Let s and rᵢ be the starting source and copy bits. The first source Hadamard produces an intermediate bit h. After the controlled copies, copy i is rᵢ ⊕ h. Write E for the set of copies receiving a Hadamard, tᵢ for their measured output bits and b for the final source read. The extra auxiliary Hadamard acts on its own bit. Fix its final read throughout the comparison. A sign convention (o,n) assigns the single negative entry to input o and output n. On a transition x to y its sign exponent modulo two is (x ⊕ 1 ⊕ o)(y ⊕ 1 ⊕ n).

If at least one copy is untouched, an allowed full output fixes h from that copy. Thus it has exactly one history per fixed start. All such outputs have equal counting and squared-amplitude weight, including both possible values of b. With m acted-on copies, the support has 2^(m+3) vertices at the final phase. If several untouched bits imply different h, that output is unreachable.

If all k copies receive a Hadamard, both h values reach every final output. Let α be 1 ⊕ o at the first source Hadamard, β be 1 ⊕ n at the final source Hadamard, and βᵢ be 1 ⊕ n at the Hadamard on copy i. The coefficient of h in the total sign exponent is

**s ⊕ α ⊕ b ⊕ β ⊕ ⨁ᵢ(tᵢ ⊕ βᵢ).**

The two histories add when this bit is zero and cancel when it is one. Under squared amplitudes the distribution is uniform on the parity half of the outputs specified by b ⊕ ⨁ᵢ tᵢ = s ⊕ α ⊕ β ⊕ ⨁ᵢ βᵢ. The path count is uniform over the entire final slice. Neither expression uses the initial copy bits in the parity shift. The auxiliary contributes the same sign for both histories. For the standard convention (1,1) the right-hand side reduces to s. Marginalizing any one parity bit removes the contrast. Adding a permanently untouched copy and ignoring it changes the original joint law by TV 1/2 when all original copies were acted on, or by zero otherwise. The argument covers every finite k ≥ 1.

**The convention tally.** With a uniform (o,n) the shift is (1 ⊕ o) ⊕ ((k+1) mod 2)(1 ⊕ n). At every k exactly two of the three alternatives to (1,1) flip parity. For all 120 starts in Z6’s k = 1,…,4 panel the three alternatives therefore flip **240 of 360** cases. Z6’s quoted 429/840 includes the 120 standard-convention cases and three seeded phase-by-phase draws per start. Reconstructing the case order and every gate gives the following breakdown.

| Cases | Parity unchanged from s | Flipped |
| --- | ---: | ---: |
| Standard uniform convention | 120 | 0 |
| Three other uniform conventions | 120 | 240 |
| Three phase-by-phase convention draws per start | 171 | 189 |
| Total | 411 | 429 |

The independent integer program also compared the full counting and squared-amplitude laws for 2,256 (k, subset, start) combinations in the standard convention, covering all starts through k = 4 and four starts per subset through k = 7. The convention sweep checks each terminal vertex again with the original draw schedule. Parity remained deterministic in all 840 full-erasure cases. [Replay with Python](check_redundant_copy_parity.py)

**A measurement consequence.** Under full erasure, suppose the final k + 1 parity bits each flip independently on readout with probabilities εⱼ. The expected signed parity relative to its ideal value is ∏ⱼ(1 − 2εⱼ), since the sign of a corrupted parity is the product of its bit-error signs. Correlated errors give a different prediction. For example, simultaneous flips of two specified bits never change parity, even at high individual error rates. Joint errors and the readout subset therefore matter when interpreting reduced parity contrast. This calculation assumes physical records and an error channel. The copy model itself specifies neither an apparatus that realizes the circuit nor an origin for its square law. For external context, Zurek’s branching-state discussion treats conditional environmental records, and Walborn et al. measured complementary conditioned coincidence fringes in a different optical apparatus. [Zurek, Eq. 6](https://arxiv.org/pdf/0903.5082#page=6) · [Walborn et al., Figs. 3–5](https://arxiv.org/pdf/quant-ph/0106078#page=6)
