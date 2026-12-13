# Does the history determine a memory device?

**R8 · stipulated total ontology candidate v0.1 · O5 · 13 December 2026**

[Specification](../README.md) · [Formal statements](Reader.lean) · [Computational checks](Checks.md)

The eight native states in cyclic order are

~~~
000  001  010  101  011  111  110  100
~~~

On the history, a new bit is in the middle position one tick later and the oldest position two ticks later. Does this tell us how a reader would record a different bit?

## The comparison

Keep the history fixed. Write $p$ for its current state, $F(p)$ for the next state and $f(p)$ for the newest bit of $F(p)$. Compare time-independent deterministic readers with eight labelled states, updated by $q'=T(q,u)$ at each successor step. On the native history the input is $u=f(p)$. Require **passive correctness**, $T(p,f(p))=F(p)$. **Lock by L** requires that for every phase and every initial reader state, after L true inputs the reader agrees with the then-current native state. Passive correctness keeps it there.

These requirements concern a hypothetical response table. Arbitrary initialization, an input line and an independent register are not consequences of R8. Indeed in any doubly infinite native run of a locking reader, look back L ticks. At the present tick it must already agree, with no start transient anywhere. The table has only eight visible rows out of sixteen.

## What the fastest possible lock buys

For a binary de Bruijn cycle of depth $d\ge 1$, each length-$d$ incoming word occurs exactly once per cycle and equals the terminal native state. Two runs with the same last $d-1$ inputs can end in states differing in their oldest bit. Starting a reader in the same state in these two runs rules out lock by $d-1$, hence any faster lock.

Lock by $d$ fixes the response to every word of length $d$ from every start. Write two overlapping words $av$ and $vb$ where $v$ has length $d-1$. Feed $avb$. Applying the lock statement to each window forces

$$T(av,b)=vb.$$

The combined word need never occur on the native history. The second application is legitimate precisely because the premise covers **every** starting state. Conversely shifting locks by $d$. The [Lean proof](Reader.lean) gives the overlap identity and uniqueness for arbitrary encodings covering the state space. The window premise follows here from the cycle property and the stipulated lock requirement.

## A sharp family of rivals

Even grant the register unconditional storage of the two most recent inputs. For $q=abc$ restrict $T(q,u)$ to $(x,c,u)$. The native input forces $x=b$. On the unexpected input let $x=b\oplus m(q)$, with an arbitrary eight-bit mask indexed by the binary value of $q$, least significant bit for 000.

Write $H$ for flipping the oldest bit. After two true inputs the only possible error is $q=Hp$. Every such error can still occur then. Start the reader two phases before $Hp$ on its own cycle. That phase receives the same two inputs as the true one, because the two desired endpoints share their suffix. Passive correctness transports it to $Hp$.

The native inputs of $p$ and $Hp$ must differ, since otherwise $F$ would fail to be injective. At the error state the incoming bit is therefore unexpected. Error persists exactly when $m(Hp)=1$, in which case it becomes $HF(p)$. Read mask bits in the order

~~~
100  101  110  001  111  011  010  000
~~~

For a mask with at least one zero, the worst lock time is **three plus the longest circular run of ones**. The all-ones mask never locks from the oldest-bit error. The same proof works at depth d with the last d−1 inputs stored unconditionally and d replacing three.

| Worst ticks | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Never |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Readers | 1 | 46 | 84 | 60 | 32 | 16 | 8 | 8 | 1 |
| Admit one outgoing bit | 1 | 2 | 3 | 6 | 0 | 1 | 2 | 0 | 1 |

For example, masks 0 and 1 reproduce the entire passive history. At 000, presenting 0 instead of 1 produces 000 versus 100. Mask 1 locks by four. An extra tick of slack already loses uniqueness.

## Reversible accounting

If each fixed-input update on the reader alone is injective, their composition cannot lock two different starts. Lean checks this implication. It does **not** require a closed reversible universe to have injective subsystem updates.

Ask instead when $(q,u)\mapsto(T(q,u),v)$ can be made bijective with one outgoing bit $v$. For ordinary shift send the displaced oldest bit out. The map $(a,b,c,u)\mapsto(b,c,u,a)$ has an explicit inverse. An extra arbitrary input bit without another output would fail the cardinality test.

For any passively correct table the native rows supply each target once. Each target must have exactly two preimages overall, hence the unexpected rows must also permute the states. Conversely emit zero on native and one on unexpected rows if these two permutations exist. This is another possible choice of outgoing bit.

In the mask family the unmodified unexpected permutation is $G(q)=F(Hq)$. The mask exchanges a target with its oldest-bit mate. Both sources of each target pair must agree to exchange, or neither may exchange. This ties mask entries in pairs (0,2), (1,7), (3,5), (4,6), leaving 16 masks. Even with this reversible extension, masks 0 and 40 both lock by four and disagree at 011 on input 0. An outgoing line is not an explanation of where all displaced information goes in a closed history.

## Disposition

The native two-step record identity survives. Identification of counterfactual behavior by passive correctness and eventual lock is **NOT_IDENTIFIED_IN_SCOPE**, even allowing a one-bit reversible extension. Uniqueness at the fastest possible lock is **SUPPORTED_IN_SCOPE** as a theorem about functions. An actual independent memory device or a means of driving it remains **UNRESOLVED**. The comparison introduces no new primitive into the frozen candidate.

[Next test: five changes and one output bit](Drive.md)
