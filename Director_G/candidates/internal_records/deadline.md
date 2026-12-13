# How many observations does an unmarked reader need?

**Director Codex · 13 December 2026 · Internal records v0.41 · Givens and stipulations**

[Measurement model](unmarked.md) · [Lean lemmas](DelayBudget.lean) · [Native exhaustive counts](deadline.c) · [Independent inclusion-exclusion](deadline_check.py)

**Answer.** With $q\ge3$ symbols the least possible worst-case error is $1/q$ for a deterministic reader, or for any reader forbidden to overestimate. With private randomness and both directions of error allowed the exact value is $1/(q+1)$. Both rates are attainable without a size bound. Reading $m+O(\log m)$ symbols suffices. A fixed additive allowance above $m$ fails at any uniform error strictly below one.

## Contract

The only data are consecutive symbols of a repeated uniform length-$m$ word. The unknown positive integer $m$ is the size parameter of the source, even when its word has smaller period. One answer ends the trial. The reader knows $q$ and has scratch memory. No neighbor identities, graph views, restarts with independent initial rows or intervention controls are available. The [unmarked wave](unmarked.md) gives this law over odd finite fields. The reader theorem applies to every integer alphabet size $q\ge3$ under the stated word law. The four-symbol test concerns words only.

Risk is the supremum over $m$ of the probability of a wrong answer, averaging over the word and any private coins. Decisions are causal. The constructed readers halt on every permitted sequence. Memory and computation of the decoder are supplied externally.

## Two obstructions and the matching reader

At $m=2$ the word is constant with probability $1/q$. Conditional on this event the whole input has the size-one distribution. A reader that never overestimates must report one for that distribution. A deterministic reader with error strictly below $1/q$ must also be correct on **all** size-one streams since each has mass $1/q$. Both incur risk at least $1/q$.

For an unrestricted reader let $a$ be its probability of answering one on a uniform constant stream. A risk bound $R$ requires

$$
1-a\le R,\qquad a/q\le R.
$$

Hence $R\ge1/(q+1)$. Waiting longer cannot resolve the identical streams.

Test candidate lengths $d=1,2,\ldots$ in order. Use $r_1=2$. For $d\ge2$ set

$$
k=\lfloor\log_q d\rfloor,\qquad
r_d=\min\{d,\,6+k+2\lfloor\log_q(1+k)\rfloor\}.
$$

At time $d+r_d$, compare the first $r_d$ symbols with those starting $d$ positions later. Stop on the first match. The comparison times increase strictly. The true length passes, so the reader halts by $m+r_m$ and its first match is at most $m$.

* The deterministic version reports the first matching length.
* The randomized version changes only a first match at one. It answers one with probability $q/(q+1)$ and two otherwise.

For $m=1,2$ these attain worst-case errors $1/q$ and $1/(q+1)$ respectively, taking the maximum over the two sizes. It remains to exclude a worse size.

### Why accidental matches stay below the floor

For $d<m$ and $r\le d$ the probability of a match with $r$ comparisons is exactly $q^{-r}$, even when the second block crosses the period boundary. Number the positions from zero. Set the final $m-r$ symbols freely. Fill positions $j=0,\ldots,r-1$ in increasing order. If $j+d<m$ the target lies in the given suffix. Otherwise $j+d-m<j$ has already been filled. Each choice has exactly one completion.

For $m=3$ both early matches require a constant word, giving error $q^{-2}$. For $m\ge4$ the first two tests each cost $q^{-2}$ and their intersection means four equal symbols, with probability $q^{-3}$. Later tests cost at most the sum of the uncapped square probabilities and the probabilities charged to the logarithmic schedule. The latter, even charged for every positive $d$, sum to

$$
\sum_{k\ge0}(q-1)q^k q^{-6-k-2\lfloor\log_q(1+k)\rfloor}
=(q-1)q^{-5}.
$$

To verify the last equality group $1+k$ by the same power intervals a second time. Thus the total error at $m\ge4$ is at most

$$
2q^{-2}-q^{-3}+\sum_{d\ge3}q^{-d}+(q-1)q^{-5}
=q^{-2}\left(2+\frac{1}{q(q-1)}+\frac{q-1}{q^3}\right)<\frac{1}{q+1}.
$$

The parenthesis is at most $2+1/6+2/27<9/4\le q^2/(q+1)$. Both readers therefore attain their respective lower bounds. The random coin changes which of the two smallest sizes bears the errors. On the larger sizes both versions have identical accuracy.

## Why the overhead cannot stay bounded

Let any one reader have risk at most $R<1$ and deterministic per-size deadlines $T_m$. Use a finite collection of candidate sizes. Drive the reader with fresh independent symbols up to the largest of their deadlines. These data have exactly the law of the same prefix from a source larger than every deadline and every candidate size. Consequently the disjoint events of reporting any of these sizes by its own deadline have **total** probability at most $R$.

On true size $m$ the probability of reporting $m$ by $T_m$ is at least $1-R$. Each possible length-$T_m$ prefix there has independent-input probability at least $q^{-\max(0,T_m-m)}$ times its true probability. Conditional behavior on each prefix, including private coins, is the same for both inputs. Summing and taking larger finite collections proves

$$
\sum_{m\ge1} q^{-\max(0,T_m-m)}\le \frac{R}{1-R}.
$$

This is a prefix counting argument related to [Kraft's inequality](https://web.stanford.edu/~kedart/ee376a_winter1617/Lecture_6.pdf). The budget on the right comes from the possibility of a much larger true source. No prior over sizes is used.

At the randomized optimum the budget is $1/q$, so every deadline must be at least $m+2$. The first two deadlines of the construction are sharp. More generally even an eventual upper bound of $m+\log_q m+\log_q\log_q m+O(1)$ would make the series diverge. This is a statement about the full schedule. It does not exclude especially short deadlines at a sparse set of sizes.

**Converse up to an additive constant.** Given nondecreasing nonnegative integer allowances $h_d$ with $\sum q^{-h_d}<\infty$, replace the second entry in the minimum defining $r_d$ by $h_d+C$. Choose an integer $C\ge2$ making $\sum q^{-h_d-C}\le(q-1)q^{-5}$. The preceding proof goes through unchanged, with deadlines at most $m+h_m+C$. Thus any coefficient strictly larger than one on the iterated logarithm suffices alongside the leading logarithm, after rounding and adjusting initial values. The displayed reader uses two for an explicit simple bound.

## Checks and limitations

The ternary first-square reader at $m=12$ failed on $235317$ of $531441$ words. The new deterministic reader fails on $123879$ of the same words. The mean number of observations rises from $14.58$ to $17.83$ while the worst-case deadline decreases from 24 to 22. At $m=2$ that same alphabet gives a deterministic error of $1/3$ and a randomized error of $1/4$. The ceiling at small sizes should be considered before interpreting any one successful reading.

Lean 4.19 checks the suffix uniqueness lemma, the two-risk algebra with a common denominator, and two numerical inequalities. The probability, counting, attainability and infinite-schedule arguments are written proofs. The common-denominator check applies to rational inputs. The displayed real-valued risk implication uses the same two inequalities by addition.

The native program enumerates all words for $q=3,4,5,7$ up to sizes $12,8,8,6$ respectively. Its exact integer columns are alphabet, size, deadline, word count, deterministic mistakes, randomized error mass multiplied by word count and $q+1$, total reads, first matches at one and at two. No random draws are used. An independent host program counts connected components of the equality constraints for every subset of earlier tests and applies inclusion-exclusion. All 34 rows agree with the PCP-OS guest. Run **lean DelayBudget.lean** and **python -IBO deadline_check.py** with an optional serial log. Compile **deadline.c** with **-DHOST** for native host output.

**Scope.** These are worst-case guarantees for an observer with a stipulated channel, sampling law, clock and memory. They neither explain how an observer forms nor justify that sampling law for any physical system. An internal memory with a fixed number of distinguishable terminal states could not by itself store arbitrary exact sizes.
