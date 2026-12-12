# A finite circuit for the joint S₃ orbit detector

**Candidate physical model and resources.** Three standard-color probes traverse their respective based loops once on the same static field preparation. Each has a dual color kept at the root. This construction realizes the [49-outcome measurement](partner_readout.md) with homogeneous binary and ternary mixing ticks, monomial transport, and a reversible neutral pointer at that root. The phases used are in μ₆. The construction specifies auxiliary representations, routing and workspace; they are additions to the measurement protocol. It does not establish their availability in a material system or synthesis from electric and magnetic Hamiltonian evolution alone. [Program circuit convention](gates.md) · [Group-covariant measurement dilation](https://arxiv.org/abs/quant-ph/0407054)

## Preparation and transport

Use the circular standard representation ρ with ρ(s) exchanging the two color coordinates and ρ(r)=diag(ω,ω⁻¹), ω³=1. A sharp neutral source label and a sign-representation source label map by a binary Hadamard to the symmetric and antisymmetric combinations of |00⟩ and |11⟩ in color ⊗ dual color. The symmetric output prepares the required invariant pair. This map intertwines the gauge actions: reflections exchange |00⟩ and |11⟩ and rotations fix both. The sign source is a completion of the gate; only the neutral source is occupied initially.

For a directed edge v→w with group label g, a reversible transport exchanges a traveler at v with one at w, acting by ρ(g) in the forward direction and ρ(g)† in reverse. The identity ρ(h_w g h_v⁻¹)ρ(h_v)=ρ(h_w)ρ(g) makes this a gauge-preserving monomial gate on the field and routed charge. Its phases are third roots. Positions, controls and inverse traversals must follow the selected route. Each traveler returns to the common root before any joint read.

## A ternary measurement gate

A pair basis element |i,j⟩, i,j in {0,1}, labels the input column (b,f)=(i XOR j,(−1)^j mod 3). Add one unused gauge singlet with f=0 in each b block. The six outputs are group labels sᵇrˡ and transform by conjugation. Within each block use

$$V_{(b,l),(b,f)}=\omega^{-lf}/\sqrt{3}.$$

Each block is unitary by 1+ω+ω²=0. On the four color columns these amplitudes are the conjugate standard-representation matrix elements divided by √3. Thus on the normalized returned pair for g the group-label probabilities are 2/3 at g, 1/6 at each other element of the same parity and zero otherwise. The two extra columns are uniform on rotations or reflections, respectively, and hence invariant.

The two sides of V carry **different coordinate representations** of the root gauge action. To make a gate commuting with a single fixed symmetry, use a tagged source sector and tagged output sector, and swap them with V forward and V† backward. On their direct sum this is a 12-dimensional involution with exactly three equal-magnitude entries in each row and column. It commutes with the block-diagonal gauge action because V intertwines the two representations. The binary preparation uses the same tagged-swap construction on its two source and two target modes. If an operation shares a register with other invariant sectors, act on a fresh neutral d-level scratch by F_d in the inactive sectors and by identity on scratch in the active sector; this keeps a common degree d throughout that tick. The occupied active input leaves that scratch unchanged. Serialize the three ternary gates if a tick permits degree three. [Lean certificate](native_readout/S3Trine.lean) · [Gate and gauge-action replay](native_orbit_read.py)

## A pointer that records only the orbit

For the three output labels t=(h₁,h₂,h₃), assign one of 49 codes O(t) by taking the lexicographically smallest simultaneous conjugate. At the common root perform the degree-one permutation

$$|t,z\rangle\longmapsto |t,z+O(t)\bmod 49\rangle.$$

The pointer z transforms trivially. The update commutes with every root transformation, because O is constant on the entire orbit. Reading z after starting it at zero sums precisely the tensor-product label effects in that orbit. No physical record of a representative is needed. This is a local permutation on the co-located registers under the program's homogeneous-tick convention. A device with bounded gate arity would additionally need a decomposition into its own gates.

Reversing the ternary maps after the copy need not reset the probes. For three identity holonomies the all-identity report occurs with probability (2/3)³. Conditioned on that report, each reversed map occupies its added singlet with probability 1/3; the probability that at least one probe is in padding is 19/27. This prevents treating the ancillas as freely reusable after the measurement.

## A cube-root-only alternative with a different probe

If only permutations and homogeneous degree-three μ₃ gates are available, the binary Bell preparation above cannot be made exactly from a sharp state by a fixed unitary circuit: after k ternary gates every coordinate probability is an Eisenstein norm divided by 3ᵏ, which excludes 1/2. There is nevertheless a deterministic population readout on the same padded apparatus. Start the six-label output register at the sharp identity (invariant under conjugation) and run the tagged ternary swap backward. Its input-sector state is (|00⟩+|11⟩+|pad₀⟩)/√3. Transport the color components through the selected loop, leave the neutral pad coherent with a known phase, and apply the swap forward. This requires a calibrated bypass with equal elapsed time and a controlled transport that is identity on the pad.

For a true even label g, the output is exactly g. For a true odd g, the matching label has probability 4/9 and each of the other five outputs has probability 1/9. In fact the amplitudes are [χ(h⁻¹g)+1_{h even}]/3. The one-pair response commutes with root conjugation; its even input block is identity, and its odd-to-odd block is (3I+ones)/9 with nonzero determinant. Its tensor power is therefore invertible on orbit populations just as in the original construction. The [exact circuit replay](native_orbit_read.py) checks all 36 probabilities and the determinant. This alternative can reconstruct all 49 populations using one traversal per generator without a binary preparation tick. Perfect one-shot parity discrimination of the original Bell detector is lost. The new probe trades the binary gate for a coherent neutral bypass.

## Back-action control

As a separate test of back-action, prepare the equal superposition over one orbit of n conjugate label tuples. Copying only the orbit preserves this state. If a raw representative is also tagged with squared strength η and that tag is discarded, the reduced state is (1−η)|O⟩⟨O|+η I_O/n. Its return to the invariant subspace is 1−η(1−1/n). The joint system including a transforming tag can still be gauge invariant. The return tests the original subsystem after the tag is lost.

For a six-member orbit a fully resolved raw tag leaves only 1/6 invariant return; the neutral orbit pointer gives 1. PCP-OS evaluated the response for orbit sizes two, three and six. All 84 displayed values agreed to the part per million with an independent density-matrix partial trace. [Guest source, plot and measured receipt](native_readout/guest)

![Subsystem invariant return as representative information is recorded](native_readout/guest/orbit_return.svg)

**Scope of the result.** Under the explicit register and tick assumptions, the circuit supplies the joint outcome probabilities used for population reconstruction and a gauge-invariant record. It preserves coherence inside an output-label orbit at the pointer-copy stage. Projecting a nonprojective detector outcome can still disturb the input. The finite circuit specifies correlations and back-action; assigning a single occupied outcome to those correlations would require an additional physical claim.
