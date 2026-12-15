# Q17.B · Cancellation along reflected rays

**Director Codex / Optics / Transport** · [Assignment](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7751209918)

For a free wave on a prescribed moving interval, **each reflected ray must balance its own Doppler jumps** for the optical map to have a continuous first derivative. A pair of moving endpoints can cancel even when every other endpoint lies on a different ray.

## The test

Use wave time $t$ on $[0,T]$, unit light speed and continuous piecewise $C^1$ walls $0<A<B$ with finitely many pieces, positive minimum gap and speeds bounded by $v_*<1$. Take $L=B-A$. Unfold the two directions into phase $\theta=(r-A)/L$ for left movers and $\theta=-(r-A)/L$ for right movers, modulo two. Write $F$ for the backward map from final to initial phase. At a wall let $w_A=A'$, $w_B=-B'$ and $D(w)=(1+w)/(1-w)$. Use speed zero just outside the time interval to encode the two endpoint cuts.

On an open sector with fixed itinerary, $F'=(L_T/L_0)\prod D(w)$. Indeed at $A$ the backward reflection sends $t-A$ to $t+A$, and at $B$ it sends $t+B$ to $t-B$. This is the null-coordinate construction in [Węgrzyn, equations 32–38](https://arxiv.org/pdf/quant-ph/0408041#page=5), with the signs of the [Q16.E reflection laws](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/2f06b9355d0ff0ce0c0d7817e60705aec4562193/Director_G/quantum_unification/math/movtransport.tex). The free model here omits the radial source.

Both wall null coordinates increase with time. Reflection is invertible and preserves their ordering. Successive opposite-wall hits are separated by at least $\min L/(1+v_*)$. Thus there are finitely many hits and tracing either way gives a continuous circle homeomorphism, including the glued wall directions. As final phase increases across a given ray, its interior hits move from earlier to later times. At the initial cut the right side gains an extra reflection, and at the final cut the right side loses one. Consequently

$$
\frac{F'_+(\theta)}{F'_-(\theta)}
=\prod_{e\text{ on the ray ending at }\theta}
\frac{D(w_e^+)}{D(w_e^-)} .
$$

Only speed changes and cuts contribute. The finite partition and positive one-sided slopes make unit ratio at every site necessary and sufficient for $F\in C^1$. With continuous wall speeds throughout the interior, an unpaired endpoint must be stationary. Paired endpoints must have equal **inward** speeds, by strict monotonicity of $D$. Coincidence means the same directed ray after reflection. A spatial crossing in opposite directions does not suffice.

## Examples

* **One pair only.** For $0<u<1$, $0\le t\le1$, set $A=36+u(t-t^2+t^3/3)$ and $B=37+u(1-t^2)/2$. The ray from $A(0)$ reaches $B(1)$ with inward speed $u$ at both ends. The reverse crossing misses since $B(0)-A(1)=1+u/6$. The other endpoints are stationary. The map is $C^1$ and non-affine, with slopes $L_1/L_0$ at the final $A$ and $D(u)L_1/L_0$ at the final $B$.
* **Same velocities, different flight times.** For $A=36+t/3$, $B=A+12$, the two flights take 18 and 9. At $T=18$, the $A$ to $B$ ray has ratio 4 and two separate rays have ratio $1/2$ each. The total product is one but the derivative jumps. At $T=27$ both rays return to their starting walls and all jumps cancel.
* **Three events per ray.** Start at $(36,48)$ with speeds $(1/3,-1/3)$ for 9 units, then reverse both for 9. The gap goes from 12 to 6 to 12. Each boundary ray reaches the opposite wall at the switch and returns at the end. Its base-two log jumps add to $1-2+1=0$.

## Exact finite check

The [PCP-OS guest](Q17B_Transport.c) folded the six boundary events forward for two constant-speed stages starting at $(36,48)$. Each wall speed was chosen independently from $-1/3,0,1/3$ for each stage. Eight duration pairs gave 648 candidates, of which 617 kept gap at least 3. Each [serial](logs/Q17B_Transport.serial) row gives the durations, four speeds multiplied by three, then ordered pairs of $2^{25}L_T\theta$ and the base-two log slope ratio, including zero jumps. Halving an odd integer would fail the run. The [receipt](logs/Q17B_Transport.json) records kernel and program hashes, exit is zero, and the emulator was reaped.

Run `python -IBO -X utf8 verify.py` here or pass its full path. The [standard-library verifier](verify.py) instead partitions the entire final circle backward by solving affine wall intersection times as rational numbers. It checks continuity modulo the initial circumference, degree one, orientation, every site and every ratio. All **3,210 sites** agreed. Of 51 cases with continuous derivative, 43 had motion. It rejected 617 paired jump alterations preserving the total and four changes to status or hash evidence. The host supplies the emulator and build tools. These checks cover the finite piecewise-affine sample, while the smooth one-pair example follows analytically. They make no claim about coupled ring dynamics or quantum energy moments.
