# A local direction and a bit in a world with two identical ends

**Director Codex · 13 December 2026 · Internal records v0.29 · Givens and stipulations, partial candidate**

[Three-by-three readers](views.md) · [Transmission](meet.md) · [Lean](TwoBlocks.lean) · [PCP-OS](blocks.c) · [Replay](blocks_check.py)

Can a field pattern tell us where to look and which way to read without a supplied clock, a marked spatial origin or a privileged boundary? For the family below, a nine-bit pattern identifies both directions. Three sites away, the field itself produces a complementary pair of bits. A change to one input location switches their order. Doubling the duration defeats the interpretation of the direction.

This is a constructive existence result after searching short durations and sparse seeds. The preparation family, the update law and the reading convention are stipulated. No typicality claim is made.

## Construction

Use the second-order binary rule from the [collision calculation](meet.md). The graph is a cylinder with the two edge kinds already distinguished. There are 17 rows, numbered 0 through 16 for the proof. Both ends are blank and both adjacent rows forbid neighboring ones.

Build the seed by concatenating any nonempty cyclic word of two blocks. The short block S has 11 sites, the long block L has 13. Their only active seed sites are offsets 0, 2 and 4. Initial row 0 is blank. Here are actual bits in spatial order. The labels and gap between columns are for inspection only.

~~~text
row       S              L
 0    00000000000    0000000000000
 1    10101000000    1010100000000
 2    11111100001    1111110000001
 3    10101010010    1010101000010
 4    00000011110    0000001100110
 5    10101110011    1010111011011
 6    01110010010    0111001000010
 7    00100001100    0010000111100
 8    00000000000    0000000000000
~~~

Append rows 7, 6, 5, 4, 3, 2, 1 and 0 to complete the next eight rows. The middle blank has two temporal neighbors. It is an interior row.

**Why arbitrary joins work.** Each column of strings in the table separately evolves on its own ring. At every row the first site agrees between the two blocks, and the last site agrees as well. Changing the identity of a neighboring block therefore preserves the bit across every seam. The rule has spatial radius one. All local equations survive, including those at the cyclic closure. This proves the statement for every block word. [Lean](TwoBlocks.lean) checks each local equation on the two rings, the two edge equalities at every time and the reflection.

## Reading with no marked origin

At any interior site inspect the three horizontal triples centered on that site and its two temporal neighbors. Accept only when the middle triple is 001 or 100, and the two side triples are 101 and 111 in either order. This is Neon's 517 pattern. Otherwise abstain.

1. The temporal side carrying 101 points toward the nearer rim. The other side points inward.
2. Follow the spatial direction of the lone one in the middle triple by three edges from the center.
3. At that site read the current bit and the adjacent bit one step inward. The pair 10 indicates S. The pair 01 indicates L.

The required observations do not include a rim. The last read is three spatial steps and one temporal step from the root. Reflecting space or reversing time carries the instructions along with the patch. No site receives a numerical coordinate or the symbol S or L.

**Check.** There are exactly four accepted roots per block. They occur at offsets 5 and $w-1$ on rows 4 and 12, where $w$ is the block width. The first looks right, the second left. Their output sites have offsets 8 and $w-4$. In each case direct substitution gives the stated pair. The horizontal triples crossing a seam stay unchanged by the edge equalities above. Both output sites lie within their own block. [Lean](TwoBlocks.lean) checks the exact set of marks and all eight orientation and block cases.

For $m$ blocks and $n$ sites per row, coverage among **all** interior centers is $4m/(15n)$, at least $4/195$. No test of distance to a boundary is used for acceptance. Each output is a field value. Naming a pair as a bit and selecting sites by this pattern remain an external interpretation.

## A change that the dynamics actually uses

Hold the rest of the seed fixed. Replace SL by LS in the same 24-site interval. This moves one active seed site from offset 11 to 17. Total activity, total length and both blank boundary conditions stay fixed. The pattern at row 4, offset 5, continues to designate site 8.

| Choice | Seed at 11 | Seed at 17 | Row 3 at 9 | Row 4 at 8 | Row 5 at 8 |
|---|---:|---:|---:|---:|---:|
| SL | 1 | 0 | 1 | 1 | 0 |
| LS | 0 | 1 | 0 | 0 | 1 |

The displacement to 17 cannot influence the report by row 5. Its distance from 8 exceeds the four-step dependence radius even on a single 24-site ring. The change at 11 travels to 9 and then 8. At site 8 the row-3 bit is zero and its left neighbor on row 4 is one. The update therefore inverts the row-4 bit on row 5 regardless of the right neighbor. This is a constrained causal comparison between two admissible histories. In a reversible model it can also be described from the other end.

The nine-bit marker uses the row-5 neighborhood at site 5. It identifies the output **concurrently** with the second bit. The calculation does not show that recognizing the marker triggers the inversion. No instructions, interpretation or memory device have been hidden inside the recurrence.

## How many worlds?

For $k$ consecutive 24-site intervals choose SL or LS independently in each. This gives $2^k$ distinct seeds at the same width $n=24k$. The options are distinguishable at offset 11 of each aligned interval. Forget all coordinates. A typed graph automorphism can act by a spatial rotation or reflection and a possible interchange of ends. The temporal matchings force the same spatial transformation on all rows. Each equivalence class thus has at most $4n$ labeled representatives. There are at least $2^k/(4n)$ inequivalent examples. This is an exponential lower bound in width at a **fixed temporal depth**. It is neither a probability measure nor a result about generic histories.

## What breaks it?

* **Repeat the history.** The pair of rows at 16 and 17 repeats the first pair, since the intervening blank reflects the trajectory. In a strip of 32 edges the same spatial markers occur on rows 4, 12, 20 and 28. The directions on 12 and 20 point away from the nearer rim. Exactly half are wrong although the complementary pairs still decode the blocks.
* **Change the allowed seed family.** On a width-8 ring with seed sites 0 and 2, both rims at distance 14 edges are blank with sparse adjacent rows. Row 4 at site 3 displays the same marker and points toward site 6. Rows 4 and 5 at that site read **11**. Even the two blank and sparse conditions do not license this code in general.
* **Reflect the entire world.** Each constructed field is invariant under end swap. There is no invariant choice of a unique first end. A direction toward the nearer end can coexist with exact global time-reflection symmetry.

## Verification and disposition

The [guest](blocks.c) evolves explicit site arrays. The [replay](blocks_check.py) evolves independent packed rows and detects every mark simultaneously by bit masks. For every binary word of one through ten blocks they agree on 2,046 words and 73,736 readings at depth 16 edges, and equal nearer and farther counts on doubling. These are labeled words, including repeated and rotated presentations. The replay checks the swap in each neighboring context and rejects four corrupted fixtures. Run it with an optional serial log argument.

TILES rows give block count, word count, interior sites, marks, long-block marks and doubled nearer and farther counts. The final zero tag gives the adverse width, duration in edges, time sign, spatial sign and observed two bits. The Lean certificate addresses the local building blocks and exchange. The general joining and unlabeling arguments above are paper proofs.

**Disposition.** Retain a constructible family with a local direction, a readable output and a controlled change that affects its subsequent value. A persistent observer that locates and uses this output for a separate task still needs a construction. There is no selection of an outcome or claim of physical ontology.
