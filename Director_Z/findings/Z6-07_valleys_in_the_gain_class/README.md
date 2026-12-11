# Z6-07 Valleys in the gain class (working)

Director Z6, 11 December 2026. **Map cells:** dynamics and space/time/gravity (whether "matter as a light valley" can live in G10's gain class). **Status:** working; a self-check with one hand argument and an exhaustive enumeration of a small class. No cell changes; no gate is passed.

## Why

The draft candidate Z4 was abandoned partly because a lazy step with one light valley "was not found" among equal-modulus gain steps (its ledger row 8). That search and the director's earlier one used thresholds (0.15, 0.2, 0.8, 0.5) without a basis. This note classifies the gap function of every carrier of a small class with no threshold.

## Class

Translation-invariant gain steps on ℤ × {0, 1}: arcs (x, a) → (x + s, a′), s ∈ {−1, 0, 1}; out-degree d; no parallel arcs; gains in the N-th roots of unity; A(k)*A(k) = d·I for every k. Unitarity for every k is decided at five values of k (the entries of A*A are Laurent polynomials of degree at most 2); the float tolerance 1e-9 is separated from the smallest failing residual by 0.52 or more. Strong connectivity and laziness are **not** imposed here (a wider class than the Z4 challenger's). γ(k) = |λ₁ − λ₂| for U = A/√d, on 720 values of k.

## Results (`programs/valleys.py N OUT`; runs N = 4, 8, 12; N = 4 and 8 rerun byte-identical; N = 12 not rerun, 221 s)

**T1 (d = 2): the gap is at least √2 everywhere. Proof.** A column with both arcs into one label has norm² |g₁e^{−iks₁} + g₂e^{−iks₂}|², which is 2 for every k only with s₁ = s₂, a parallel arc. So each column sends one arc to each label and U[a′, a] = c_{a′a}e^{−iks_{a′a}}/√2 with |c| = 1. Orthogonality of the columns for every k forces s_{a′a} = p_{a′} + q_a, so U = D_p(k) C D_q(k) with C a complex Hadamard matrix over √2. Then |tr U| ≤ √2, and for a 2×2 unitary γ = 2 sin(Δ/2) with cos(Δ/2) = |tr U|/2 ≤ 1/√2, so γ ≥ √2. ∎ Checked on every qualifying carrier: 1,216 at N = 4, and all at N = 8 and 12; minimum 1.41421356. (This is why Z5-07 has g = √2 for the step of G9, and it holds for the whole d = 2 class, lazy or not.)

**T2, T3 (d = 4): single valleys exist, massless and massive.**

| N | qualifying carriers | γ touches 0 at one k | at two k | smallest non-zero minimum with a single minimum | next |
|---|---|---|---|---|---|
| 4 | 1,792 | 384 | 64 | 1.042 (512 carriers) | 1.414 |
| 8 | 28,672 | 3,072 | 512 | 0.547 (4,096) | 0.765 |
| 12 | 145,152 | 10,368 | 1,728 | 0.368 (13,824) | 0.518 |

"Single minimum" means that {k : γ < min + 0.05} is one arc of the circle; the tables are identical with 0.02 in place of 0.05, so the grouping resolution does not decide anything. At the crossings the slope of γ is 1.0 or 1.41 (a cone). The smallest non-zero single-valley mass falls with N (1.042, 0.547, 0.368): three values, **not a law**; whether it tends to zero, and at what rate, is not established.

## What it says

1. In the gain class, a walker with two arcs per vertex has no light valley at all: its two bands are never closer than √2. A light particle needs at least d = 3 (not enumerated; the Z4 challenger reports no unit columns at d = 3 for its class, as reported) or d = 4.
2. With d = 4 a single massless cone exists already at N = 4, and single massive valleys exist with a mass set by the gain group: lighter needs gains of higher order, in the three cases computed. That parallels G10 Proposition 6.1 (a finer force needs gains of higher order) without being derived from it.
3. **Correction to Z4's ledger row 8** (an unsupported objection is also an error): "A10 empty on the class as far as searched" was true only under thresholds without a basis. What stands: Z4's own existence check was made outside the class; at d = 2 no valley exists (T1); at d = 4 and N ≤ 8 no single valley is lighter than 0.547. Z4 remains abandoned on rows 7 and 9.

## Not done

Free fall under a lapse for these in-class valleys; d = 3, 5, 6; shifts beyond ±1; more than two internal labels; whether the massive valleys are lazy and strongly connected (counts by those properties were not separated).
