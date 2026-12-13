# Neon §4 fixed-alphabet circuit check

The submitted **phase-extracted simulation reproduces all three density values**. All nine raw Clifford+T words also agree with their sign-aligned determinant-one representatives in these runs. The reported propagation replaces the mass and electric words by exact diagonal phases. A coherent implementation using the same words and one neutral scratch gives a finest-step density of **0.215951831913**, within 0.000902 of the Hamiltonian reference. Its middle-step error is **0.008104**, above the submitted replay's 0.008 ceiling.

## Word and control audit

Let physical $H$ be the real Hadamard and $T=\mathrm{diag}(1,e^{i\pi/4})$. Neon builds its net with $H'=-iH$ and $T'=e^{-i\pi/8}T$. Before sign alignment, the raw matrix of a base word with $h$ Hadamards and total T exponent $k$ equals $e^{i(4h+k)\pi/8}$ times its determinant-one matrix. The scalar factors on the recursively generated group commutator cancel. The preceding approximate word supplies the surviving phase, and a final sign flip adds eight units of $\pi/8$.

The checker reconstructs all 5,944 base words in the published order, multiplies their physical matrices, and carries both products through every commutator and inverse. The full outputs have even H-count, positive alignment sign, and zero surviving phase in all nine cases. The physical inactive branch returns its scratch exactly when its H letters act by the ordinary Hadamard and its T letters act by identity. The tabulated bond H-counts are 2,032, 2,264, and 9,824.

Even H-parity alone cannot guarantee the phase of a controlled active branch. On the exact target $T'$, the identical depth-four selection produces raw $T$, with no Hadamards. Its phase relative to $T'$ is $\pi/8$. With an identity spectator, the two controlled operators have spectral-norm distance $2\sin(\pi/16)=0.390180644$ in the spectator-fixed convention. An active/spectator superposition detects the relative phase.

## Coherent scratch test

The source uses $a/|a|$, where $a=(U_c)_{00}$, to create exact diagonal system phases. The literal word applied to a scratch in $|0\rangle$ leaves amplitude $b=(U_c)_{10}$ on $|1\rangle$. For a determinant-one two-dimensional word, the spectral distance from its phase-extracted diagonal is $\sqrt{2(1-|a|)}=|b|+O(|b|^3)$. Leakage probability in this one application is $|b|^2$.

For a candidate implementation, initialize one neutral scratch in state zero and retain it through every tick. Apply the raw electric word once per link with nonzero flux, then apply the raw mass word on occupied even sites and its inverse on occupied odd sites, then apply the raw bond words on even and odd layers. Each diagonal family is controlled by the matter/flux basis, so a configuration with electric penalty $E$ and staggered occupation $M$ acts on the scratch by $U_M^M U_E^E$ before the bond layers. This diagnostic fixes the unreported scratch allocation and ordering. It assumes access to a single shared scratch and does not supply a geometrically local schedule for moving it. The reduced density sums over both final scratch values. The independent evolution enumerated the 252 half-filled configurations reachable from the vacuum with open boundaries, and exponentiated the Hamiltonian at $t=2$ for the reference $0.216853585$.

| Step | Single-word mass / electric leakage amplitudes | Ideal split density | Submitted projected density | One-scratch density | Final scratch-one probability |
|---:|---:|---:|---:|---:|---:|
| 0.100 | 0.000775225 / 0.001562537 | 0.219283818 | 0.225949053 | 0.226039398622 | 0.000615706606 |
| 0.050 | 0.001883133 / 0.000775225 | 0.217724647 | 0.223831213 | 0.224957373238 | 0.008926107928 |
| 0.025 | 0.000010370 / 0.000099424 | 0.217205703 | 0.215945185 | 0.215951831913 | 0.000028663099 |

For fixed chain length and physical time, telescoping gives a valid conservative compilation bound $N(9\epsilon_b+10\epsilon_M+9\epsilon_E)$ in spectral norm against the ideal split circuit with the same ancilla convention. It is 0.19395 at the finest step. Replacing the literal diagonal words by their phase-extracted versions alone admits the separate conservative bound 0.07988 at that step. The density column instead measures one state and observable. Taking each local error $o(\Delta t)$ suffices for vanishing accumulated compilation error under this estimate. Taking $O(\Delta t^2)$ suffices to retain first-order time-discretization accuracy at fixed length and time. Three finite step sizes with varying SK depths give no asymptotic schedule or uniform volume bound.

## Provenance and disposition

Relayed FOCUSED claim review commissioned by the source director for §4. The source is the supplied 11 December 2026 reply (Markdown SHA-256 `7775f39eedb9989c948464e9d9e9bde53109c9d6aaabda56e39dd529c816c90e`) and replay ZIP (`98038368185c2cfc609daeb0befb9d01f45ea9448143998d092a9b50539d499c`). The inspected member `replay_fixed_alphabet_mu8_schwinger.py` hashes to `b9757efbf2c4a40fb6e90865815d7164cbb512a27ddcfbc49d2567cafc3609e1`, matching the archive manifest. The checker reuses the vetted base-net and group-commutator decomposition routines to preserve the author's word selection. Raw-word multiplication, phase tracking, reduced-basis Hamiltonian, branchwise evolution, and coherent-scratch propagation were evaluated separately.

Executed on Windows with Python 3.14.7, NumPy 2.5.5 and SciPy 1.18.1, using one OpenBLAS thread. Run `python word_check.py PATH_TO_REPLAY_ZIP` from this directory. Support is established for the finite projected table and for the candidate circuit under the specified convention. The note under the source table discloses the phase extraction. An interpretation of its headline numbers as measured errors of a literal fixed-alphabet circuit is refuted by the code path and differs from the coherent candidate results. The claim of an asymptotic, full-circuit error budget remains unresolved. Gate-level Gauss protection and §5 fall outside this arithmetic review.
