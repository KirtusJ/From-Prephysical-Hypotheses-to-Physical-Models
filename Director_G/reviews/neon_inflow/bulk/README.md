# Bulk bands and flux-phase cost in Neon's two-dimensional walk

Both claimed band integers survive a continuum calculation. The minimum positive-mass bulk gap is **0.42320208147 radians**, slightly below the 24×24 grid result of 0.425420341. The zero-flux step has a strict μ₁₂ implementation. The three reported flux drives require much larger alphabets for exact reproduction in the specified coordinate basis.

The independent replay `python -B check_bulk.py` checks the exact real-space amplitude witnesses in ℤ[ζ₁₂], tests the bulk formulas against the native 2×2 Bloch matrices, reconstructs both 24×24 Chern sums, and checks an off-TRIM gap-closing control. The analytic arguments below establish the continuum statements. Input files were the 11 December 2026 Callan–Harvey/Smith-chart packet and lines 46–86, 182–210 and 215–265 of its Python replay. No system-size or continuous-time limit is taken.

## Exact quasienergy ranges

Write W=R_z(θ)U_s(l)U_x(k), with θ=±π/6 and φ=−π/3. Let c=cos φ=1/2 and h=sin φ=−√3/2. After a fixed rotation of the transverse spin axes through φ, a single-axis factor has scalar and Pauli-vector components

$$ U_j = a_j I-i(p_j n_j+q_j\hat z)\cdot\sigma,\qquad
a_j=1-c^2(1-\cos k_j),\quad p_j=c\sin k_j,\quad q_j=ch(1-\cos k_j). $$

The directions nₓ and nₛ are orthogonal. This follows by expanding the product of two spin rotations of half-angle kⱼ/2 whose transverse axes differ by 2φ. Let u=cos[(k+l)/2] and v=cos[(k−l)/2]. They range over the full square [−1,1]² as (k,l) traverses the torus. Half the trace F, equal to cos of the positive eigenphase, reduces to

$$
F_+=\frac{\sqrt3}{2}-\frac{\sqrt3+1}{8}u^2-\frac{\sqrt3-1}{8}v^2
    +\frac{\sqrt3}{4}uv,\qquad
F_-=\frac{u^2-v^2}{8}+\frac{\sqrt3}{2}uv.
$$

F₊ is separately concave, so its minimum is attained at a corner and is 0. Completing the square in u gives its maximum at u=√3v/(√3+1), |v|=1. For F₋, convexity in u puts its maximum on u=±1. The larger boundary value then increases with |v|≤1. The transformation (u,v)↦(v,−u) negates F₋, giving its minimum as well.

| Uniform mass | Range of half trace | Global distance to 0 | Global distance to π |
|---|---|---:|---:|
| +π/6 | [0,(9√3−1)/16] | acos[(9√3−1)/16] = 0.42320208147 | π/2 |
| −π/6 | [−√3/2,+√3/2] | π/6 | π/6 |

The positive-mass zero gap has minimizers k=l=±acos[√3/(√3+1)], approximately ±0.8841144465. These are absent from the 24×24 mesh.

## Chern number by counting poles

Use Neon's convention, the band with negative complex eigenvalue argument and the oriented (k,l) plane. Write W=FI−i v·σ. The occupied line has spin along v, so the positively oriented overlap-loop Chern number equals the degree of v/|v|. The transverse components of UₛUₓ vanish precisely when

$$ a_s p_x+q_x p_s=0,\qquad a_x p_s+q_s p_x=0. $$

The left mass rotation preserves this zero set. If either p vanishes, the equations force both to vanish and give one of the four TRIMs. Otherwise the product is diagonal, hence Uₛ equals a diagonal unitary times Uₓ†. Equality of the moduli of their off-diagonal entries gives |pₓ|=|pₛ|. Since a>0 and q≤0, the two p's must have the same sign. Thus aₛ+qₓ=aₓ+qₛ=0. Subtraction gives cos k=cos l, and the original equations give k=l=±acos(3−2√3). This accounts for all six polar momenta.

At a TRIM with n coordinates equal to π, UₛUₓ=exp(i nπσ_z/3). At the two extra poles a=−q and pₓ=pₛ, giving UₛUₓ=iσ_z. For θ=+π/6, only the origin is a north-pole preimage. Its transverse Jacobian has determinant c²>0, so **C=+1**. For θ=−π/6 the map misses the north pole entirely, so **C=0**. With the opposite quasienergy convention W=exp(−iH_F), negative H_F energy designates the complementary principal-branch band and reverses these band integers. The packet actually fills the negative eigenvalue arguments in both the FHS calculation and the many-body preparation. [Fukui, Hatsugai and Suzuki](https://arxiv.org/abs/cond-mat/0503172)

Interpolating θ between the two reported masses at the same Wilson angles gives exactly one closure, W=I at k=l=θ=0. Its linear Pauli vector in the rotated transverse axes is (ck,cl,θ), with positive determinant. The π gap remains open. Hence, for a common continuous choice of micromotion, the relative π-gap winding is zero and the unit band-Chern jump occurs at the zero gap. The two band integers alone do not fix absolute Floquet gap windings. The bulk classification also does not set the exact charge in a finite half-slab after a finite-duration flux pulse. [Rudner et al.](https://doi.org/10.1103/PhysRevX.3.031005) · [Callan and Harvey](https://doi.org/10.1016/0550-3213(85)90489-4)

**Adverse control.** At θ=π/2 the four TRIM masses are π/2, π/6, π/6, −π/6. All are gapped. The same native family nevertheless has W=I exactly at the two off-TRIM momenta above. This control explains why the full polar-fiber check matters.

## Exact finite-alphabet accounting

Each real-space half-shift has four nonzero outputs of modulus 1/2, with fourth-root phases. One spin component remains and one moves in the eigenbasis of the relevant Pauli matrix. In the coordinate basis each of those two spatial outcomes has two spin components. Fold the diagonal Wilson and mass phases into the shifts. This realizes the entire unthreaded step with **four** homogeneous degree-four μ₁₂ ticks and no scratch. A schedule is explicit, with the usual distinction between a prescribed Floquet period and an autonomous repeated primitive update with its own clock.

Launch spin up at x=s=0 on the first positive-mass slice. At zero flux the full transition amplitudes to (Δx,Δs,spin)=(1,0,↑) and (0,1,↑) coincide at (√3−3i)/16. The down-to-up amplitude ratio **at output displacement (0,−1)**, meaning the down-spin amplitude divided by the up-spin amplitude from this same launch, is ζ₁₂⁷. This proves necessity of order divisible by 12 for the unthreaded coordinate unitary. Both identities follow by exact four-shift path addition.

For a spatially uniform flux A, multiplying each x translation by its Peierls factor multiplies every path to displacement Δx by exp(−i A Δx). The two equal amplitudes above consequently have ratio exp(−iA). A finite homogeneous μₘ path circuit with sharp ancillary inputs has all nonzero output ratios in ℚ(ζₘ). This holds along fixed refined postselection branches as well. At the midpoint of the first tick, A=2π/(2LₓT). In the three supplied drives M=2LₓT is divisible by four. A primitive Mth root occurs in ℚ(ζₘ) only if M divides m, by the degree of the cyclotomic compositum. Conversely, each subsequent phase is an integer power of the same root, and the four degree-four shifts give a direct μ_M construction. This is the **sharp** threshold for reproducing the specified step sequence up to its global phases in the specified coordinates. Preparing arbitrary coherent ancillary phase references changes the resource model.

| Ramp ticks T | Uniform-gauge primitive order required | First spatial Wilson-loop order |
|---:|---:|---:|
| 60 | 1,440 | 120 |
| 120 | 2,880 | 240 |
| 240 | 5,760 | 480 |

The spatial Wilson loop exp(iLₓA) already excludes a μ₁₂-valued link connection in any spatial gauge for the first midpoint. Successive uniform-gauge spacetime plaquettes carry the phase exp[i2π/(LₓT)]. Moving the spatial flux to a single seam at each time-dependent step also transforms the temporal/onsite factors and the initial state. Omitting those changes defines a different finite drive. The threshold does not concern the precision needed to approximate one final observable, or the existence of other μ₁₂ protocols that transport charge.
