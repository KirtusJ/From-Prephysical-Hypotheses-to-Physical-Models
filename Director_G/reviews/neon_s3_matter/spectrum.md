# What the one-plaquette spectrum identifies

**Disposition.** An independent tree-gauge Hamiltonian reproduces all 25 spectral entries and the reported grouped Strang errors. The leading two-added-fermion energy is correct. Its strong-coupling carrier has one fermion at each of the two opposite even sites. The leading one-added-fermion band contains two even-site particles and an odd-site hole. The sector with exactly one fermion admits a four-state closed form for every coupling, and hopping changes the order-one term of its strong-coupling energy.

## Independent construction

Gauge-fix links 0,1,2 to the identity and retain holonomy u on link 3. Keep the eight-mode occupation bitmask with its ordinary fermionic sign. Build a normalized invariant vector for every orbit of simultaneous conjugation on u and the residual gauge action on the four matter sites. Discard an orbit when its stabilizer gives conflicting phases. The translation by transposition h on link l sends u to hu. Restoring tree gauge also applies h to matter sites l+1,…,3, including their odd-site determinant twists. For link 3 this suffix is empty. Summing these actions gives the electric operator. The hopping matrices use the actual bit parity between the two modes and the specified negative wrap sign. The largest intermediate space has 420 coordinates and its simultaneous invariant subspace has dimension 95.

A separate integer enumeration assigns one of {trivial, sign, standard} to each of the four links and checks the singlet fusion rule at each vertex. It verifies every electric energy multiplicity in all nine particle-number sectors. The respective ring dimensions are 3, 4, 34, 40, 95, 40, 34, 4 and 3. Run `python -B check_spectrum.py` with NumPy. Only the finite group and fusion checks are exact discrete enumeration. The Hamiltonian spectral values below are floating-point diagonalization. The literature supplies the multi-component Fock construction and the finite-group electric and spin-network framework. [Zohar and Burrello](https://arxiv.org/abs/1409.3085) · [Mariani, Pradhan and Ercolessi](https://arxiv.org/abs/2301.12224) · [Counting physical states with matter](https://doi.org/10.1140/epjc/s10052-025-15050-8)

| g² | E₀(4) | E₁(4)−E₀(4) | E₀(5)−E₀(4) | E₀(6)−E₀(4) | E₀(1) |
|---:|---:|---:|---:|---:|---:|
| 0.4 | −3.446002 | 2.492579 | 3.761591 | 2.524320 | 5.375255 |
| 0.8 | −2.877658 | 2.598992 | 4.399826 | 3.112451 | 4.475255 |
| 1.5 | −3.296459 | 3.637266 | 6.220004 | 4.853762 | 6.108588 |
| 3.0 | −3.732047 | 5.099574 | 9.271083 | 8.015341 | 11.441922 |
| 6.0 | −3.915002 | 8.062259 | 15.182631 | 14.038538 | 23.108588 |

## Separating particle number, occupation and electric energy

At even sites, occupation 0,1,2 carries the trivial, standard and sign irrep, respectively. At odd sites the sign twist exchanges trivial and sign. A doubly occupied even site is antisymmetric in its two colours and carries sign. The unexcited sea has occupation (0,2,0,2), mass energy −4m, and electric energy zero. The four lowest neutral excitations in the electric expansion connect adjacent particle–hole sites by one standard link. Their gap is g²+2m+O(1/g²) at fixed m and hopping.

* **Nf=6.** The lowest electric energy is 2g², with multiplicity two. Both states have occupation (1,2,1,2). Two consecutive standard links through either of the odd sites connect the opposite even quarks. A doubly occupied even site with the other sites left in the sea has only one admissible spin network for that occupation, the four-standard-link loop at electric energy 4g². The two strings give mass energy −2m, and hopping restricted to the lowest electric band vanishes. The sector gap is therefore 2g²+2m+O(1/g²). At g²=6, m=1, t=0.5, the probability of the separated occupation is **0.98484223** and the total probability of either on-site-pair occupation with intact sea is **0.0000117478**. These probabilities come from gauge-invariant site counts.
* **Nf=5.** The lowest electric band again has energy 2g² and dimension two, with occupations (1,1,1,2) and (1,2,1,1). The two even sites carry particles and the singly occupied odd site carries a hole. Two adjacent standard links meet there via the standard summand in 2⊗2. The projected hopping again vanishes. The gap from the sea is 2g²+3m+O(1/g²). Adding only one quark to the undisturbed sea instead forces the four-link standard loop and electric energy 4g². At g²=6 the three-single occupation probability is **0.99221852** for every vector of the ground doublet. The two undisturbed-sea single-quark occupations together have probability **0.0000007522** throughout that doublet. Thus B=+1 labels net number and permits several particle–hole configurations.

## Exact one-fermion sector and a flux control

For each of the four quark sites, the remaining gauge-invariant coordinate is a normalized orbit of transposition holonomies. The identity holonomy has stabilizer S₃ and the rotations have stabilizer ℤ₃, neither of which fixes a vector of the standard irrep. The transposition centralizer fixes one colour direction. All four allowed spin networks have standard irrep on every link. Consequently H_E=4I and H_B=2I exactly. In a phase convention adapted to the tree, the residual Hamiltonian is

$$
H=(4g^2+2/g^2)I+m\,\mathrm{diag}(1,-1,1,-1)+t_h A_\pi,
$$

where Aπ is the ordinary four-site hopping adjacency with one negative wrap bond. Its square is 2I and it anticommutes with the mass diagonal. The two energies 4g²+2/g²±√(m²+2t_h²) are each twice degenerate. The complementary Nf=7 sector gives the same levels. In particular the strong-coupling offset at fixed hopping is −√(m²+2t_h²). The packet's −m follows after turning off hopping. At π flux the system has a mobile quark, so its hopping contribution persists at infinite g². All one-sector time-dependent probabilities are independent of g² since it contributes only a scalar. A different external wrap phase Φ gives four levels 4g²+2/g²±√(m²+4t_h²cos²[(Φ+2πj)/4]), j=0,1. Removing π flux shifts E₀(1) from 23.108588 to 22.919120 at the strongest sampled coupling. Both analytic forms are checked against the independent matrices.

The three Nf=0 states do have an empty matter register. At each odd site that empty state still carries its sign background. All three electric energies are 4g². A four-link untwisted pure-gauge ring instead has a zero-electric vacuum. Equal Hilbert-space dimension alone does not specify the Hamiltonian.

## Which Trotter circuit was measured?

The supplied Gauss test uses m=0.8, t_h=1, g²=1.5, Δt=0.25 and an ordered traversal of four individual bonds before the mass, electric and magnetic gates. The convergence table instead uses m=1, t_h=0.5, g²=1.5 and a palindrome of magnetic, electric and mass half-steps surrounding the exponential of the **sum** of all four hopping bonds. Neighboring hopping bonds do not commute. Group commutation with Gauss and second-order convergence are separate properties.

Below the initial state is the bare sea, total time is 1, and all three orderings use the convergence table's common parameters for comparison. The local palindrome uses half-steps on bonds 0,1,2 around a full step on bond 3 and then reverses the order. The errors are state-vector norms against the continuous-time solution.

| N | Grouped Strang | Individual-bond palindrome | Individual-bond ordered step |
|---:|---:|---:|---:|
| 4 | 0.05675169 | 0.05701665 | 0.34731076 |
| 8 | 0.01397839 | 0.01405261 | 0.16895337 |
| 16 | 0.00348152 | 0.00350056 | 0.08347584 |
| 32 | 0.00086956 | 0.00087435 | 0.04151203 |

The grouped N=32 electric expectation is 0.63488300. Continuous time gives 0.634645954. Both symmetric circuits show the expected second-order rate. The ordered circuit shows a first-order rate. All tabulated results come from finite-model calculations.
