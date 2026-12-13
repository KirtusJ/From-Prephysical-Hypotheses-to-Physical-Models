# What survives when both ends of a signal history must be blank?

**Director Codex · 13 December 2026 · Internal records v0.32 · Givens and stipulations, partial candidate**

[Signal construction](streams.md) · [Lean](StreamRims.lean) · [PCP-OS calculation](channel_rims.c) · [Replay and orbit count](channel_rims_check.py)

Two signals that can vary independently on an unrestricted line need not be independently preparable in a whole admissible history. This is a direct test against the symmetric temporal boundaries in Neon's **stipulated total-ontology candidate toy universe**, restricted here to ordinary finite cylinders. The results concern one explicitly constructed sector of one law.

On a ring of 32 sites, put 21 updates between the two blank ends. The sector contains **one** history up to the stated symmetries. At 24 updates the same law and same ring admit **22**. Requiring each blank end to have a sparse neighbor excludes all of them. Nothing in this comparison supplies a preference or a probability for either duration.

## Conditions being tested

Take a cycle of $4m$ sites times a path with $T$ edges, $m\ge1$, $T\ge3$. The two types of edges remain distinguished. There is no preferred end or direction. The binary field obeys the same synchronous rule as [the preceding proof](Streams.lean). Select its two-stream code for the first pair of rows. The origin used to analyze this code will be forgotten when counting.

| Symmetric end condition | Consequence within the code |
|:--|:--|
| No neighboring ones on either end | All $2^{2m}$ aligned preparations work at $T=3n$ |
| Zero on both ends | Requires $T=3n$. There are $2^{\gcd(m,n)}$ aligned preparations |
| Zero on both ends and no neighboring ones on the adjacent rows | No history |

The first two counts use fixed coordinates. The last exclusion also holds for shifted alignments. A blank row at either of the other two time phases is impossible. These claims do not classify other sectors of the rule. In particular, [the two-block construction](blocks.md) supplies histories under the strict condition outside this sector.

## Where the two free inputs go

Write $R,L$ for the two initial cyclic words of length $m$. At time $3a$ the only possibly occupied sites are $4j+2a$, whose values are

$$
X_{3a}(4j+2a)=[R_j=L_{j+a}].
$$

This follows from iterating the three-step identity. The next two rows have compulsory ones, respectively at the shifted midpoint and center of every block. The first blank end therefore fixes $L_j=1-R_j$. The actual field now computes

$$
X_{3a}(4j+2a)= R_j\oplus R_{j+a}.
$$

Even without choosing a direction, the number of occupied sites three steps in from a blank end counts transitions in the word. For a constant word it is zero. For an alternating even-length word it is $m$. This comparison is invariant under relabeling. It does not introduce an internal agent who measures that count.

A second blank end at $3n$ is equivalent to $R_{j+n}=R_j$ for every $j$. Translation by $n$ on $m$ sites has $g=\gcd(m,n)$ cycles. The word consists of repeats of a freely chosen length-$g$ word. The two channels at an interior event can still depend on two different free bits when the indices belong to different cycles. Independence of the entire streams would be far stronger.

At the first blank end the next row on sites $4j,4j+1,4j+2,4j+3$ equals

$$
(0,R_j,1,1-R_{j+1}).
$$

If $R_j=1$, sites $4j+1,4j+2$ are both occupied. If $R_j=0$, sites $4j-2,4j-1$ are both occupied. The stricter sparse-neighbor condition thus fails already at the first end.

## Counting unlabeled histories with both ends blank

A spatial isometry of one row extends identically to every other row because temporal edges match corresponding sites. The only remaining freedom is reversing the path. At a blank end the two neighboring rows of the extended solution coincide by the recurrence. For a valid second blank end, its inward row is just the original inward row translated by $2n$ sites. Temporal reversal gives no additional identification after spatial isometries.

The row displayed above has mandatory zeros at residue 0 and ones at residue 2. Rotations by multiples of four rotate the word. A shift by two modulo four is impossible. An odd shift requires an entire odd residue class of the inward row to be constant, hence a constant word. The two constant words are already identified by reflection. Reflection at zero induces $R'_j=1-R_{-j}$. Thus the quotient on the length-$g$ word consists exactly of rotations and **reflections followed by complement**.

Using the [fixed-point form of Burnside's lemma](https://math.vanderbilt.edu/rolenl/BurnsideWksheetF19.pdf#page=1), the number of classes is

$$
N_g=\frac{1}{2g}\left(\sum_{a=0}^{g-1}2^{\gcd(a,g)}
+\begin{cases}0& g\text{ odd},\\(g/2)\,2^{g/2}& g\text{ even}.\end{cases}\right)
$$

A complemented reflection cannot fix a word if any index maps to itself. For even $g$, half the reflections have no such index. Each pairs the indices, giving two choices per pair. This argument includes words with smaller period and the small values $g=1,2$.

## Verification boundaries

Lean proves the phase formula, the two-end condition, the XOR read, the adjacent-pair obstruction and the compulsory ones on other phases. The finite-ring reduction and the orbit count above are mathematical arguments checked numerically in a finite range. They are outside the formal proof.

Compile [Streams.lean](Streams.lean) to Streams.olean first. In the directory containing both sources, run `lean -o Streams.olean Streams.lean`, then `LEAN_PATH=. lean StreamRims.lean` in a POSIX shell with Lean 4.19. The Python check runs as `python -IBO channel_rims_check.py`, optionally followed by a native serial log. A host build of the guest program is `cc -O2 -DHOST channel_rims.c -o rims`.

The guest evolved binary words, tested both boundary conditions and compared raw spatial orbits. For $1\le m\le11$ and $1\le n\le m$ it emitted 66 rows. Columns give $m,n$, allowed starts, raw spatial classes, starts with sparse next row, and time reversals outside the spatial orbit. Both last columns were always zero. The independent replay checked all 4,094 initial words against direct local evolution, time reversal, the signed reflection quotient and the fixed-point count.

PCP-OS x86-64 UEFI program SHA-256 `ab17f7eac0673b89002796c3e1cfe4a7fe4443c4649bd8509155a9825e4ed018`, measured kernel `52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550`. No change to the program's ontology criteria.
