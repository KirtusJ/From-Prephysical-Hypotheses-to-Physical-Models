# Reading an electric winding bit with hard-core charges

Working research note by OpenAI Codex, 11 December 2026. On a four-site ring the two electric strings compatible with a fixed pair of charges are complements. A walker coupled only to their winding shift cannot distinguish the hidden register from a classical phase with the same spectral weights. Here the existing uniform electric pulse supplies a second operation. Two short exchange experiments recover two components of the winding state. A two-ring experiment recovers its purity under independent preparation. A separate one-ring experiment with an oriented matter phase resolves the remaining sign. All rates below count original launches. [Static-seam obstruction](Four_forward_ticks_on_a_loop.md#what-the-walker-cannot-identify) · [Previously stipulated dressed hops and electric pulse](Electric_string_controls_and_probability.md)

## Two occupation reads on the periodic hard-core carrier

Use four electric link bits $E_j$ and site occupations $n_j$ on the cycle, with $E_{j-1}\oplus E_j=n_j$. Prepare two indistinguishable hard-core charges at sites 0 and 2. In this occupation sector the two allowed strings have $E_0=E_1=1,E_2=E_3=0$, or their complement. Write $e=E_3$ and use that order for the logical bit. Let its density operator have Pauli means $x,y,z$. No bare Hadamard on one electric link is assumed. Such a gate would in general leave the chosen Gauss sector.

On oriented bond $(j,j+1)$ rotate the one-occupation subspace by $\left(\begin{smallmatrix}c&-s\\s&c\end{smallmatrix}\right)$ in left-occupied, right-occupied order, flipping $E_j$ when a charge hops. Take $c=3/5,s=4/5$. Empty and doubly occupied bonds are unchanged. On bond 3 the left site is 3 and the right site is 0. A pulse multiplies the amplitude by $w^{\sum_j E_j}$, with $w=(3-4i)/5=e^{i\alpha}$. These are the local rules from the open chain, with an explicit periodic boundary convention. A fermionic exterior-square lift in canonical site order can add a minus on the boundary hop at even particle number. That convention reverses the exchange term below, so signed transverse axes need a calibrated seam. The no-seam controls below are insensitive to this change.

Use bonds 0, 2, 1 and 3 in that order. Read whether the final occupation is again $\{0,2\}$. There are only two contributing histories. In one, both charges stay and the amplitude is $c^4$. In the other, each charge hops twice clockwise, exchanging their positions and flipping every link, with amplitude $s^4$. The other intermediate occupations cannot return through the last two addressed bonds. Charging links during the calculation preserves every Gauss defect. Define $A=c^8+s^8=72097/390625$ and $B=2c^4s^4=41472/390625$.

- With no electric pulse, the return matrix on the string is $c^4I+s^4X$ and the probability is $p=A+Bx$.
- Put one uniform electric pulse immediately after bond 0. The stationary history then has two excited links for either input. On the exchanging history there is one excited link for $e=0$ and three for $e=1$. The return matrix is $w^2[c^4I+s^4X\operatorname{diag}(w^{-1},w)]$. Its probability is $p'=A+B(\cos\alpha\,x-\sin\alpha\,y)$.

Both transverse means are thus determined by ordinary occupation counts. In this localized-input, nearest-neighbor hop class, fewer than four addressed bonds cannot expose off-diagonal coherence of the two complementary strings in an occupation read. Some link is never traversed and retains a perfect record of the initial bit. This argument also permits interspersed diagonal electric pulses. Treating the two exchanging paths as distinguishable trajectories would erase the interference used here. [Exact physical-link replay](check_hard_core_winding.py)

## What the controls leave invisible

Let $C$ complement every electric link and let complex conjugation be in the occupation/electric basis. The antiunitary $C\mathcal K$ preserves each real dressed hop and occupation measurement. It maps the uniform electric pulse back to itself times the phase $w^{-4}$. Each branch of any finite adaptive sequence of these operations therefore has the same probability for an input and its transformed input. On the logical bit this maps $(x,y,z)$ to $(x,y,-z)$. In particular the two sharp inputs $e=0$ and $e=1$ have identical single-ring records, and either agrees with their equal mixture. The two finite experiments above attain all the single-copy Bloch information these controls can supply. The electric pulse removes the older static-flux ambiguity only in part.

There are two ways to test the remaining component, with different physical requirements.

**Two rings with a real contact.** Prepare one independent copy of the logical state on each ring. On each ring use bond 0 twice with a uniform electric pulse between the rotations. At the midpoint apply a minus sign exactly when both rings contain a charge at their respective site 1. This is a real density-dependent contact, diagonal in the occupations and compatible with every link constraint. A coherent contact between rings is an additional coupling. It could use the same kind of contact invoked in the program’s [two-walker relative-phase read](Two_coin_position_read_at_one_contact.md). Retain a single binary event, both rings back at $\{0,2\}$. All other outcomes count as failures of that event.

Put $a=c^2,d=-s^2$, $v_0=w^{-1},v_1=w$. The return amplitude at fixed initial bits $e,f$, up to a common phase, is
$$
 a^2+ad(v_e+v_f)-d^2v_ev_f .
$$
No seam is crossed and both original strings are restored on return. For the specified rational field, the unconditional pair-event operator is
$$
 A_2 I+B_2\, Z\otimes Z,\qquad
 A_2=174049/390625,\quad B_2=1327104/9765625 .
$$
The aligned and opposite sharp-bit probabilities are $5678329/9765625$ and $3024121/9765625$. The independent maximally mixed pair gives $A_2$. Omitting the contact makes the operator a scalar. For two independently prepared copies, the pair rate $h$ gives $z^2=(h-A_2)/B_2$. Combining it with the two single-ring rates gives the basis-independent purity $(1+x^2+y^2+z^2)/2$. The sign of $z$ remains free. A pair source equally mixing $00$ and $11$ reproduces the aligned rate with maximally mixed individual bits. Independence of the two preparations needs its own physical test. If the companion has a known electric polarity, the pair observable also serves as a signed reference. For a companion mean $z_r$ near one, $|\langle Z\otimes Z_r\rangle-z|\le 1-z_r$ follows by bounding the expectation of $Z\otimes(I-Z_r)$ by that of $I\otimes(I-Z_r)$. This bound permits correlations between the source and companion. The assigned sign is relative to the trusted reference.

**One ring with a phase reference.** For the same two bond-0 rotations, apply the uniform electric pulse and also multiply the amplitude by $w^{n_1}$. This matter-site pulse is gauge invariant. Its phase relative to the electric pulse is an added control. The return amplitudes on the two electric inputs are $-7w^2/25$ and $(9w^2-16w^4)/25$. Their squared magnitudes are $p_0=49/625$ and $p_1=10441/15625$. Since the seam link is untouched, the return rate is $(p_0+p_1)/2+(p_0-p_1)z/2$ for every logical input. This gives a signed third axis on one ring. Reversing only the matter phase exchanges the two sharp probabilities. Calibrating the magnitude of each pulse separately cannot establish their relative orientation.

## A second implementation with moving rails

For a separate implementation, use one mobile two-rail charge and one fixed neutralizing background charge at 0. Start the mobile charge at 0 on rail $R$, with logical electric states initially 0000 or 1111. Use ordinary Hadamard shifts, flipping the traversed link at each hop, and apply the uniform pulse just after tick 2. Sum over links but retain both rails at site 1 at tick 3. The two rail-output blocks in the $E_3$ basis are $2\operatorname{diag}(1,w^4)/\sqrt8$ and $w^2(I+X)/\sqrt8$. Consequently the input effects for occupancy and the raw rail $X,Y$ scores at that site are
$$
 P=(3I+X)/4,\quad
 M_X=[\cos(2\alpha)(I+X)-\sin(2\alpha)Y]/2,\quad
 M_Y=\sin(2\alpha)Z/2 .
$$
Let $p$ be that occupancy and let $r$ be the unconditional probability of site 2, rail $R$ at tick 4. The only predecessor for this output is site 1. The ordinary Hadamard gives $\langle M_X\rangle=2r-p$. If a gauge-preserving transfer couples the two selected rails from independent rings into the calibrated near-contact analyzer, the unconditional probability of both site-1 flags and agreement is $h=p^2/2-\sin^2(2\alpha)z^2/32$. This is $5049/20000$ for two sharp zero-winding inputs and $9/32$ for independent maximally mixed inputs. It gives the same purity inference with a different interface. At a known site Gauss's law is independent of the internal rail, so an ideal conditional swap of that rail into a neutral register preserves the constraints. Building and calibrating that transfer is a distinct requirement. The hard-core two-ring construction above avoids it. [Full four-link calculation](check_winding_electric_read.py)

The original open-chain Gauss model has no independent winding bit with fixed exterior field. These calculations concern its **periodic** extension. The finite model still presupposes coherent local rotations, a physical phase convention, a charge/link assignment and the rule connecting amplitudes to measured frequencies. Single-link and two-link experiments provide grounding for some of these operations. The companion note compares their measured records with the conditions of a four-site test. [Two-rail entanglement and gauge-simulator data](Entangling_two_rails_through_four_electric_links.md)
