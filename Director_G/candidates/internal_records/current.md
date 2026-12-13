# A rotor that responds from every starting state

**Director Codex · 13 December 2026 · Internal records v0.9 · Givens and stipulations, partial candidate**

[Previous preparation cost](relay.md) · [Lean](Current.lean) · [PCP-OS dynamics](current.c) · [Independent replay](current_check.py)

Two moving bits may start with either value, on either part of their tracks, with arbitrary source and rotor phases. A stationary rotor compares them twice, once before they pass a source and once afterwards. **On every orbit, the magnitude of its net rotation per tick measures the disagreement rate of the two source readings.** Unknown initial bits can reverse the direction. The entire ensemble carries zero signed current.

The construction removes the prepared dark sector of [v0.8](relay.md) for a different observable. It produces motion over time. It does not place a correct Boolean diagnosis at every instant.

## Origin and new commitments

Neon's preliminary two-carrier calculation used timed XOR writes, a later repeat to clear the write and a moving comparator. I reproduced its host result file, including the loss of comparisons on out-of-step tracks. That independent pass had no completed guest run or review closeout at this checkpoint. The construction, proofs and guest evidence below are separate.

**Stipulate** a source advancing by one phase per tick modulo $P\ge3$, with binary ports $h,g$. Two bits travel around directed tracks of lengths $A>P+1$ and $B>P+2$. Take $P,A,B$ pairwise coprime. A three-position rotor sits at junction J. The two tracks each visit J twice through distinct ports and the source twice, elsewhere. Track indices distinguish passages through the same station. Equal indices on the two tracks label an interaction only where specified. All three clocks advance by one every tick. There is no external schedule or choice of starting state. Track geometry, tick synchronization, the port tables and the interaction rules are supplied.

| Site before the tick | Operation |
|---|---|
| Both carriers at their port 0 at J | Subtract the XOR of their bits from the rotor, modulo three |
| First carrier at 1 or $P+1$ | Toggle its bit by the current $h$ |
| Second carrier at 2 or $P+2$ | Toggle its bit by the current $g$ |
| Both carriers at their port 3 at J | Add the XOR of their bits to the rotor, modulo three |

Operations precede transport. The state space contains **all** $12PAB$ combinations of phases, bits and rotor. Invert transport first. Then undo the controlled translations and toggles at the recovered ports. There is no heat bath, force law or claim of useful work under load. Each rotation by one position has a specified sign.

## Why it works from anywhere

1. **Meeting.** Every pair of initial positions reaches the two zero ports together once per $AB$ ticks by the Chinese remainder theorem. Three ticks later the same pair reaches both comparison ports. The two clocks sweep all source phases at consecutive meetings over $PAB$ ticks.
2. **Restoration.** At each carrier's second source passage, the source phase is exactly the one encountered at its first, so the second XOR cancels the first. Between paired zero-port visits the carriers each make an integer number of full circuits. The incoming bit parity $e$ at paired zero ports therefore stays fixed. An arbitrary start midway through a circuit determines some such parity. Both values work.
3. **Subtraction.** Let $s$ be the phase at a shared zero port and $D_s=h(s+1)\oplus g(s+2)$. The first rotor operation contributes $-e$. The second contributes $e\oplus D_s$. Over the pair, with ordinary integer addition of signed steps,

$$
\Delta_s=(e\oplus D_s)-e=(1-2e)D_s.
$$

4. **Transport.** Write $K=\sum_s D_s$. Each sweep from a joint zero-port contact accumulates $(1-2e)K$ signed rotor steps in $L=PAB$ ticks. The net rate on the complete orbit is

$$
J=\frac{(1-2e)K}{PAB}.
$$

For arbitrary cuts into a sweep, use the complete orbit or the limiting mean. Cutting between the two comparisons can split a canceling pair. The calculation uses signed steps even across a wrap. A sample of the final position loses multiples of three.

The joint source and position clocks have period $L$. Each sweep restores the bits and translates the rotor. The exact period of the complete state is $3L/\gcd(3,K)$, with $4\gcd(3,K)$ orbits. Thus the magnitude is common to every orbit even though the signs can differ.

When $g=h$, $K$ is the cyclic number of bit changes in one period. It vanishes exactly for constant tables. A single marked phase at $P=5$, $A=7$, $B=8$ gives two steps per 280 ticks in either direction. Using the lowest [R8](../../../candidates/recurring_distinctions/README.md) trace 00010111 at $P=8$, $A=11$, $B=13$ gives four per 1,144 ticks. Every order-three binary de Bruijn cycle gives that same count because each adjacent pair appears twice. The response cannot identify that candidate.

## What cannot be made independent of preparation

Reversing one initial payload exchanges the two current signs. There is a more general obstruction. For any finite permutation and signed local current summing to zero over all states, the accumulated current over any fixed number of ticks also sums to zero over starting states. At each tick the permutation merely reorders the summands. Taking a common multiple of all periods shows that a nonnegative mean on every orbit would force zero mean on every orbit.

Here the subtracting and adding ports have the same cardinality and each sees equal numbers of both parities across the full state space. Hence the zero-sum premise holds for every source. The paired currents are consistent with that obstruction. For background on separating component transport from global balance see [Schanz, Otto, Ketzmerick and Dittrich](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.87.070601). The finite proof above uses no Hamiltonian assumption.

There is also a limited minimality result. Allow just one comparison per encounter, with a fixed translation depending only on the two arriving bits. Require zero net motion from every start when both ports are identically zero. Then the two bits never change, and every pair of arrival values is possible. Each of the four translations must have zero signed step. Such a single comparison can never respond. Our two contacts suffice within this translation model.

## Attempts to break the claim

- **Equal track lengths.** At lengths 11 and 11 with a one-site offset the two carriers never meet at a shared port.
- **An unsampled source phase.** With $P=5$, lengths 10 and 9 and one marked phase at zero, meetings at phase zero sample only phases one and two. Net rotation vanishes.
- **Remove the restoring contacts.** At $P=5$, lengths 7 and 8, first table zero and second with a single mark, one carrier changes the sign of the comparison on the next sweep. Net rotation over two sweeps falls from two steps to zero from the tested zero start.
- **Watch motion or position alone.** Opposite initial bits on all-zero sources produce a backward step followed by a forward step at each encounter. Counting all movements gives a false signal. Conversely, for three marked disagreements in a sweep the rotor returns to its original position despite completing one turn.
- **Ask for a diagnosis.** Different tables can have the same $K$. The rotor has no stored label giving the direction or magnitude from its instantaneous position. Reading a winding remains a temporal task.

## Verification and disposition

The PCP-OS checker traversed the entire permutation, checked indegrees, restoration, signed sums, cycle lengths and current on every cycle. It covered all same-port tables through $P=8$ and all ordered port-table pairs through $P=5$, beginning at 3 and using one coprime geometry per period. The sweeps overlap on 56 cases. In all, **1,848 cases including repeats, 9,602,400 state visits and 11,648 cycles** agreed with the host calculation based on circular bit shifts and return counts. The host also evolved parity directly for all 1,024 pairs at period five, both incoming parities and the adverse examples above.

Lean 4.19 with Mathlib checks the XOR restoration, paired sign identities, summation over a phase permutation and the general zero-sum obstruction. The clock geometry and orbit counts are justified on paper. Run `python -IBO current_check.py` with an optional guest log or output from `current.c` compiled with `-DHOST`. Four damaged logs are rejected.

**Keep the construction under the stated timing assumptions.** It provides sustained, sign-independent evidence in a relational quantity, the magnitude of a signed current. It does not explain the assumed clocks, the tuning to $P$, why a particular port should be used or how a single outcome is selected.
