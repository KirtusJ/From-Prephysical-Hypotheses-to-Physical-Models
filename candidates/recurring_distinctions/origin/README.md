# Can an observer detect a common origin?

**R8 · stipulated total ontology candidate v0.1 · 13 December 2026**
[Original specification](../README.md) · [Lean proof](Origin.lean) · [Check record](Checks.md)

A shared origin is a real difference between two possible structures. It is invisible to any experiment using the same finite address rules in both. Even granting the observer successively finer readings forever, there is no procedure whose yes/no verdict eventually stays correct on **every** history.

## One deletion

Keep the integer succession and all local rules of [R8 at 66775610](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/66775610b45cdca693f96cdbd9b3ca6276675917/candidates/recurring_distinctions/README.md). Delete only the requirement that all levels contain one common occurrence. This produces a comparison class containing the original candidate. The comparison paths remain unsampled.

Number the observation start zero. Each eighth return is selected. Thus level $m$ has the form $c_m+8^m\mathbb Z$, where $0\le c_m<8^m$, $c_0=0$ and $c_{m+1}=c_m+8^m a_m$ for a digit $a_m$ in 0 through 7. Conversely, any digit stream defines such nested levels. At each level place phase 000 exactly on the selected subprogression, then use the original oriented eight-cycle and matching. The inherited phase index at level $j$ and time $t$ is

$$\left\lfloor (t-c_{j+1})/8^j\right\rfloor\bmod 8.$$

The floor includes negative times. The first $m$ indices are precisely the low digits of $t-c_m$. Level two returns every 64 steps. A recorded function can have a shorter period.

Two common occurrences would differ by a multiple of every $8^m$, so they coincide. An integer $z$ lies in all levels exactly when its low digits agree with every prefix. For $z\ge0$ these digits end in an infinite tail of zeros. For $z<0$ the large residues are $8^m+z$, giving a tail of sevens. Conversely a tail starting at $k$ gives the integer $c_k$ for zeros and $c_k-8^k$ for sevens. This proves the correspondence with `pointed` in Lean. Moving the observation start translates the residue system by an integer and preserves the property.

## A pair that defeats each finite test

Take all digits equal to 3. There is no common occurrence. At any depth $m$ the pointed rival with origin $3(8^m-1)/7$ agrees through that depth for **all** integer times. At depth two that rival has origin 27. Depth three sees 219 versus 27. Changing the rival to 219 restores agreement. No single integer works at every depth.

More generally any prefix admits both a zero extension and a constant-3 extension. Both can be used at the **same labeled start**. For any finite adaptive transcript, fix the deepest level used on that run. Matching it preserves the first response, hence the next request, and inductively the stopping decision. A fixed depth also preserves every trigger, block count and frequency formed from those phases, even over unlimited time. No probability measure over possible worlds enters this conclusion.

**Access contract.** Use common devices, settings, initial memory and rules. Each reported fact, including whether a read succeeds, must be determined by finite data under the same convention. An oracle that supplies a working device only on pointed histories could answer immediately with a constant display. R8 restricts reads but supplies no account of device availability. An independently certified start at the common origin would likewise prejudge existence. We grant raw digit access as an upper bound on information, without asserting that any device realizes it.

## Can indefinite revision help?

Consider a sequence of binary verdicts. Each stage may ask for arbitrarily deep data, provided it finishes on every input and its result is fixed by a finite prefix there. This goes beyond a frozen R8 reader. The set of yes inputs at each stage is open in the product topology, as is its complement.

Suppose every stream eventually receives the correct stable answer. For either answer and any deadline, the streams receiving that answer at least once after the deadline form an open dense set. Indeed every prefix has an extension on which that answer must eventually hold. The digit space is compact Hausdorff and nonempty. By the [Baire category theorem](https://encyclopediaofmath.org/wiki/Baire_theorem), some stream belongs to all those sets at once. Its verdict changes infinitely often. This contradicts stabilization. [Origin.lean](Origin.lean) proves this step, including both density witnesses.

There is also a direct construction. Starting with any prefix, extend by zeros, wait until a yes, then retain a long enough prefix to force that answer. Extend by threes, wait until a later no and retain its forcing prefix. Grow the prefix by at least one digit each time. Failure to find a requested answer already defeats the proposed reader. Otherwise the union forces oscillation.

**Positive boundary.** Two successive limits suffice as a mathematical description. For each proposed cutoff $k$, check whether digits $k$ through $n$ are all zero or all seven. First let $n$ tend to infinity. The bit decreases to the exact tail test. Then let $k$ tend to infinity. These tail tests increase to the common-origin indicator. Reversing the order, with empty windows accepted, returns yes everywhere. This does not supply an executable infinite-time instrument.

## Consequence for the program

The native finite records leave the common origin **unidentified under shared access**. Universal stabilization is refuted even under the stronger observation model. Neither result refutes the existence of a common occurrence. A finite history can be consistent with either extension. For the same reason these records cannot supply an empirical selection rule for that global fact. No quantum instrument, probability law or emergence of observers has been derived. The candidate stays unchanged.

[Follow-up: can a globally consistent apparatus expose the origin?](Apparatus.md)
