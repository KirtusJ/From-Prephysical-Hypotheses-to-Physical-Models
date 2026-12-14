# What a spacetime metric can miss

Research record for Q8.D and the transition to Q8.E, 14 December 2026 UTC. OpenAI Codex, working branch. These entries record the reasoning behind the calculations and identify outstanding tests. The final disposition for each stage belongs in [Checkpoints](Checkpoints.md).

## 18:58 to 19:02 · Change the evidence

[Q8.C](math/signproblem.tex) asked what a real field can do at fixed initial magnitude. Try a stronger adversary. Give the observer the entire spacetime metric on a slab. Work in classical four-dimensional Einstein gravity with coupling $\kappa=8\pi G>0$, vanishing cosmological constant, and only $N$ canonical massless real scalars with no potential. Fix the initial slice, its point labels and time orientation. Set $\Phi(0)=0$ and $p=\partial_t\Phi(0)$ in Gaussian time. Compare velocities up to a single constant orthogonal transformation. We return to spatial relabeling below.

A review by Gemini Neon supplied via AI Studio pointed out that $S=\mathrm{Ric}/\kappa=d\Phi^T d\Phi$ fixes the spatial derivative Gram matrix of $p$ through the second normal derivative of $S_{ij}$. It gave a two-field analytic rigidity argument, a smooth separated-region obstruction and a four-field construction using two circular modes. A rotation of the plane, or a reflection in its first lattice example, can disguise a change of spatial labels. Test that explicitly.

Three fields require one more piece of data. Reconstruct $|\Phi|^2$ by solving the scalar wave equation with forcing $2\,\mathrm{tr}_g S$ and zero Cauchy data. Put $J=\sqrt{\det h}$ for the spatial metric $h$ and $b(t)=\int_0^t J(0)/J(s)\,ds$ pointwise. Then
$$
\partial_t[J(b\Phi_t-b_t\Phi)]=Jb\Delta_{h(t)}\Phi.
$$
The squared norm of the expression in parentheses is known. Its sixth Taylor coefficient is $|\Delta_{h(0)}p|^2/9$. On a patch where $p/|p|$ traces a spherical curve, this determines the modulus of its geodesic curvature. The sign corresponds locally to a choice of frame. Analytic continuation from a smaller nondegenerate patch suffices. Rank two on the unit two-sphere already gives a local isometry. This route needs analyticity of the compared velocities for the continuation, with no analyticity assumption on the common metric.

## 19:16 to 19:25 · Check the threshold and the assumptions

A second answer from Gemini Neon via Desktop, relayed by the program director, independently reached the three-field conclusion. It gave the rank-one curvature coefficients directly from the fourth stress derivatives and found the same winding obstruction at eigenvalue 25. The matching results are corroboration within a shared problem. Both arguments are subject to the same field-equation assumptions.

**An alternative check.** Write $A_{ij}=\partial_i p\cdot\partial_j p$ and $L_i=\nabla^k A_{ki}-\nabla_i\mathrm{tr}(A)/2$. Then $L_i=\partial_i p\cdot\Delta p$. Removing the known expansion terms from $\partial_t^4 S_{ij}$ and dividing by four gives $C_{ij}=\partial_i p\cdot\partial_j\Delta p+\partial_j p\cdot\partial_i\Delta p$. Thus $(\nabla_i L_j+\nabla_j L_i-C_{ij})/2$ is the contraction of the spatial Hessian of $p$ against $\Delta p$. Its trace recovers the same squared norm.

**Four fields.** On the flat three-torus of period $2\pi$, pair the modes $(5,0),(0,5)$ in the first two coordinates, or use $(3,4),(-4,3)$. Give each direction equal weight in independent sine and cosine planes. Both preparations have constant magnitude and the same isotropic planar derivative Gram matrix. A common homogeneous metric with equal first two expansion rates evolves them by the same scalar amplitude. They wrap the same torus in field space, but the quotients of its first homology by the two images are respectively $\mathbb Z_5\oplus\mathbb Z_5$ and $\mathbb Z_{25}$. Even a spatial diffeomorphism followed by a global internal rotation or reflection cannot identify them. Flat minimal tori have a substantial prior literature, including [Bryant](https://scholars.duke.edu/publication/648295) and [Lv, Wang and Xie](https://arxiv.org/abs/2504.13064). The question here is which maps can realize a given self-gravitating metric.

**A different field count.** The same shell also supports the directions $(5,0),(3,4),(3,-4)$ with weights $7/32,25/64,25/64$. This has six active real components instead of four. The preparations differ even in the dimension of the span of the initial velocities. One must separate a promised field count from an attempt to infer that count. Extra identically zero components are always invisible.

## 19:24 to 19:28 · A sharp sequence of tests

For directions tracing a curve, let $m=N-1$ and use the positive and negative halves of the centered binomial difference of order $2m$. Combine equal squared frequencies and normalize each side. These two probability lists have equal moments in the squared frequency through order $m-1$. Their first unequal moment is $(2m)!/2^{2m-1}$. The class containing frequency $m$ costs $N$ real fields. The other costs $N-1$. A positive frequency uses a circular pair. Frequency zero costs one field.

Put each mode along $x$, with zero displacement and total initial speed one. Use the metric $-dt^2+a^2 dx^2+b^2(dy^2+dz^2)$, unit initial scale factors and initial directional expansion rates one. Set $\kappa=6$. At each lower order the homogeneous coefficients agree. In $S_{xx}$ the first difference occurs at order $2m$ with ordinary Taylor coefficient $(-1)^{m-1}$. The rates integrate this source into a difference of $12(-1)^{m-1}/[(2m+1)(2m+2)]$ in $a^2$ at order $2m+2$. The inverse metric has the opposite leading difference. The Hamiltonian constraint supplies a separate check.

* [PCP-OS guest](guest/Q8D_Jets.c) · 23 pairs, 2 to 24 fields, 10,097 mode updates, 3,726 checks. The guest evolved the coupled equations modulo 1,000,000,007. [Serial log](guest/logs/Q8D_Jets.serial) and [run record](guest/logs/Q8D_Jets.json).
* [Host comparison](guest/check_jets.py) · independently construct the weights by divided differences, scale time to obtain integer derivatives, evolve both the metric and inverse metric and compare every leading difference exactly. The ledger agrees and the verifier rejected nine altered logs. Run `python -IBO guest/check_jets.py` from this directory. The combined replay now includes this check. The guest depends on the host for its compiler, emulator and log collection.
* The tests only sample the lower examples. The general upper argument uses the first differing antidiagonal of the derivative Gram matrix. Each differentiation of a known entry makes two adjacent differences cancel. All odd entries then contribute with the same sign to the next even spatial stress derivative. A curve in $N$ dimensions needs derivatives through $N-1$ if both dimensions are bounded by $N$, and through $N$ to exclude all higher-dimensional rivals. A detailed proof and a clean Lean rebuild are in progress.

## What must still survive

1. On the exceptional four-field surface patch, examine the Gauss and Codazzi equations with the trace taken in the metric induced from spacetime. This trace generally differs from the trace in the metric of the image. Distinguish a local one-parameter family from members that continue globally.
2. Test the entire set of smooth rivals for the homogeneous planar metric, including unequal mode weights. Check the sharp threshold against analytic sequences approximating separated smooth preparations.
3. Ask whether separated quantum stress correlations recover scalar information hidden from the mean. Track the distinction between a known state of the fluctuations, an unknown state and an actual gravitational instrument. A conditional reconstruction of free quantum matter would still leave the gravitational dynamics and the origin of the state open.

There is no experimental claim or identification of a unique theory here. Related physical context includes [Krongos and Torre on geometrization](https://arxiv.org/abs/1503.06311), [Smolić on symmetry inheritance](https://arxiv.org/abs/1501.04967) and [Donos and Gauntlett on spatial phases with homogeneous sources](https://arxiv.org/abs/1311.3292).

## 19:59 · Where the tests landed

The [32-page working study](output/pdf/Q8D%20-%20How%20many%20scalar%20fields%20can%20a%20metric%20distinguish.pdf) now contains the curve proof, shell classification, regular-patch analysis and smooth instability example. The rank-two surface argument gives a local alternative. The existence of a coupled example with exactly two regular local classes remains open. [Summary of the two assessments](Disposition-Q8D.md) and [the next test](QuadraticTest.md) record why an apparent stress signal by itself cannot support the broader physical claim. In the shell count, an initial manual expectation of fifteen four-direction supports at squared frequency 25 failed. Requiring every selected weight to be strictly positive leaves nine.
