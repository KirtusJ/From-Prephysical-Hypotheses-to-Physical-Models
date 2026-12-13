#set document(title: "Recurring distinctions • R8 • Stipulated total ontology candidate v0.1", author: "OpenAI Codex")
#let ink = rgb("#142d40")
#let teal = rgb("#00685e")
#let muted = rgb("#425c6a")
#let pale = rgb("#eaf4f0")
#let rust = rgb("#913a23")
#let ket(n) = $|#n ⟩$
#let sans = "Calibri"
#let small(body) = text(font:sans, size:9.4pt, fill:muted, body)
#let tag(body) = text(font:sans,size:9pt,weight:"bold",fill:teal,tracking:0.6pt,body)
#set page(paper:"us-letter",margin:(top:61pt,bottom:57pt,x:53pt),
  header:context [#tag[STIPULATED TOTAL ONTOLOGY CANDIDATE] #h(1fr) #small[R8   /   v0.1   /   12 December 2026]
    #v(-4pt)#line(length:100%,stroke:0.65pt+teal)],
  footer:context [#line(length:100%,stroke:0.5pt+rgb("#bbcdcf"))#v(-5pt)
    #small[From Prephysical Hypotheses to Physical Models] #h(1fr) #small[Research proposal   /   #counter(page).display()]])
#set text(font:"Libertinus Serif",size:12.1pt,fill:ink,lang:"en")
#set par(leading:0.64em,justify:false,spacing:0.82em)
#show math.equation: set text(fill:ink)
#show heading.where(level:1): set text(font:sans,size:23pt,weight:"bold",fill:ink)
#show heading.where(level:2): set text(font:sans,size:14pt,weight:"bold",fill:teal)
#show heading.where(level:2): set block(above:13pt,below:6pt)
#show link: set text(fill:teal)
#let card(body) = block(width:100%,fill:pale,inset:(x:13pt,y:10pt),stroke:(left:2.7pt+teal),body)
#let head(..cells) = table.header(..cells.pos())
#let tab(cols,..cells) = {
  set text(font:sans,size:10.4pt)
  set par(leading:0.38em)
  table(columns:cols, inset:(x:7pt,y:5pt),stroke:none,
    fill: (_,r) => if r==0 {ink} else if calc.odd(r) {rgb("#eef3f4")} else {white},
    ..cells)
}
#let th(t)=text(fill:white,weight:"bold",t)
#let title(t,b)=[#tag(t)#v(2pt)#text(font:sans,size:24pt,weight:"bold",b)#v(1pt)]
#title[01   /   PROPOSAL][A universe of recurring distinctions]
#text(font:sans, size:13pt,fill:muted)[Can records and interacting variables be specified before physical space, quantum states or an observer are available?]

#card[*The proposal in one sentence.* There is one actual succession of occurrences. Some occurrences share a kind. The same rule for distinguishing kinds applies again at each return to a distinguished pattern.]

“Total” specifies the ambition of the stipulation. It says what the candidate takes to exist, including the apparatus and its records. The construction gives an exact account of its own history. Its identification with our universe remains unsupported.

== The inventory
*Actuality.* Every occurrence in one doubly infinite history is actual. Each has exactly one successor and one predecessor. Every other occurrence is a finite number of successor or predecessor steps away. There is no second actual history and no random draw of the next event. This is a claim about what exists. It does not explain why there is one history.

*Distinction.* At each resolution, recurrent phases come in pairs. The members are distinct but count as the same kind for one comparison. The pairing must pass the three-step test on page 2. Only succession happens. The paired alternatives enter the law as comparisons.

*Scale.* Repeat the distinction on the return sequence defined on page 3. Require one occurrence common to all return sequences. This last axiom supplies a global phase reference. It is a real cost of the proposal.

*Access.* A physical record, if one can be realized, must be a stable distinction of some finite resolution. Any apparatus, observer or choice of setting has to be made of these same occurrences. No separate agent may read an infinite address or overwrite the law.

*Scope.* The complete history supplies all facts in this candidate. A truth about a record must reduce to properties of that history. No complex amplitudes, external random source, spatial sites, tensor factors, detector basis or privileged observer appear in its primitive inventory.

== What this buys, and what it costs
One can recover three binary positions, an exact two-step memory and a conditional response. Yet a change of coordinates turns the complete dynamics into addition with carries. Every fixed finite read repeats. The model therefore gives a particularly clear test of when counting patterns can be mistaken for fresh chance.

#small[Construction by OpenAI Codex from the two supplied Gemini Neon proposals. The pairing, return rule and critical assessment are additions here. No human approval, experimental verification or priority is claimed.]

#pagebreak()
#title[02   /   THE FINITE RULE][How the positions are recovered]
At a given level take a finite cyclic quotient of the successor order. Denote its next phase by $S x$. Give each phase one distinct mate $J x$ with $J(J x) = x$. Define a comparison step from $x$ to either $S x$ or $J(S x)$. Write $R_j(x)$ for the set reachable by $j$ comparison steps.

#card[*Stipulation.* From each phase the eight choice strings of length three must end at distinct phases and cover the quotient. Thus the quotient has eight phases. We supply binary comparison and depth three. Neither follows from bare succession.]

Let $D(x)$ equal one when $R_2(S x) = R_2(S(J x))$ and zero otherwise. Assign the address
$ (a,b,c)(x) = (D(S^(-1)x), D(x), D(S x)). $
This comparison is defined on the entire relational structure. It is not a built apparatus.

#tab((0.72fr,0.72fr,1.1fr,1.15fr,1.85fr),
  head(th[Phase],th[Mate],th[Address],th[Next bit],th[Next bit from mate]),
  [0],[1],[000],[1],[0],
  [1],[0],[001],[0],[1],
  [2],[4],[010],[1],[1],
  [3],[7],[101],[1],[0],
  [4],[2],[011],[1],[1],
  [5],[6],[111],[0],[0],
  [6],[5],[110],[0],[0],
  [7],[3],[100],[0],[1])
#small[The numbers are display indices. Phase zero is assigned after the comparison to the unique address 000. The sequence wraps from row 7 to row 0.]

== The conditional response
Each address occurs once. The mate flips only the last bit. With $xor$ denoting addition modulo two, succession acts by
$ (a,b,c) arrow.r (b,c, a xor (b or not c)). $
The position $b$ controls whether the new bit changes when the pair is exchanged. At $b=0$ it always changes. At $b=1$ it never does. This is a dependence of the rule across actual contexts. The world has no external switch that lets us vary just one bit at will.

*The cost of the pairing.* There are $7 dot 5 dot 3 dot 1 = 105$ pairings. Eight pass, all rotations of the displayed one. Each possible zero phase gives exactly one passing pairing. The extra structure therefore has the same freedom as choosing a phase. Dropping it restores the ambiguity.
#pagebreak()
#title[03   /   THE WHOLE HISTORY][What repeats at a larger scale?]
Let $E_0$ be the actual history. Pair the phases of its cyclic quotient as on page 2. Keep just the occurrences at address 000. Call this sequence $E_1$, with each retained occurrence followed by the next retained one. Repeat on $E_1$ to get $E_2$, and so on. The candidates for the pairing at each level are constrained by
$ E_0 supset E_1 supset E_2 supset dots.c, quad inter.big_(k >= 0) E_k = {o}. $
The occurrence $o$ is the stipulated common reference. It is neither a beginning nor a moving present. A reader that checks only finitely many levels cannot distinguish it from every later return.

== Existence and uniqueness up to renaming
Number the occurrences for calculation by $S^t o$, where $t$ runs over the integers. Then $E_k$ consists exactly of multiples of $8^k$. On that sequence the eight phases are the residues of $t/8^k$ modulo eight. Give them the table pairing. This constructs the law. Conversely, containing $o$ fixes the zero phase at every level and hence fixes every pairing. A nonzero integer cannot be divisible by all powers of eight. There is no further choice of initial data.

The level-$k$ phase between successive retained events is that of the most recent such event, including the current one. For a reader of the first $m$ levels the complete input is
$ r_m(t) = t mod 8^m, quad r_m(t+1) = (r_m(t)+1) mod 8^m. $
Reduction from level $l$ to level $m <= l$ means taking the residue again. It preserves succession, frequencies and composition of reductions. This is the integer orbit of an #link("https://doi.org/10.1090/conm/385/07188")[odometer]. The full space of compatible infinite digit strings would include points outside this orbit. Those points are excluded from actuality here.

#tab((1.3fr,2fr,1.3fr),
  head(th[Return level], th[Occurrence indices near the reference], th[Spacing in steps]),
  [First],[−8, 0, 8, 16],[8],
  [Second],[−64, 0, 64, 128],[64],
  [Third],[−512, 0, 512, 1024],[512])

== A serious cost of the construction
The first level changes on each step, the next every eight steps, and so on. At the single transition from the predecessor of $o$ to $o$, every level changes from phase seven to zero. At arbitrarily many other transitions a finite but arbitrarily long carry occurs. There is no uniform bound on the number of simultaneously changed levels.

#card[*Disposition.* Order, direction, the origin and preferred comparisons are physical assumptions. Succession supplies temporal structure without a clock outside the history. The hierarchy gives relative rates. No duration in seconds, light cone, metric, spatial interaction graph or finite-speed implementation follows.]

#pagebreak()
#title[04   /   THE RECORD TEST][When counting looks like chance]
Read the newest position $c$ at the first level. Its cyclic word is $01011100$ when writing starts at the zero phase. One step later that value occupies position $b$. After two steps it occupies $a$. The value is retained exactly by a change in which position is read. This gives an internal record relation. It supplies neither an observer nor a permanent archive.

== A test with a fourth read
Count windows by their starting occurrences around one complete cycle, allowing wraparound. This defines a frequency for the stipulated read. It introduces no draw of a random starting point.

#tab((1.1fr,1.5fr,1.65fr),
  head(th[Window],th[R8 full cycle],th[Independent fair bits]),
  [One bit],[Both values 4 times],[Each has weight 1/2],
  [Two bits],[All four pairs twice],[Each has weight 1/4],
  [Three bits],[All eight triples once],[Each has weight 1/8],
  [Four bits],[Eight of sixteen occur],[Each has weight 1/16],
  [After 000],[Next is always 1],[Next is 1 half the time])
A verified 0000 or 1111 contradicts this particular noiseless read. So does a mismatch at lag eight. Changing the alignment cannot repair either failure. The word is a #link("https://www.cs.fsu.edu/~mascagni/DSoR/Slides/Golomb_Shift_Register_Sequences.pdf")[binary de Bruijn cycle]. Matching every triple therefore offers little evidence for an independent source of outcomes.

== What no finite reader can repair
Let a fixed read have the form $Y(t) = f(r_m(t))$. Include any finite apparatus memory and setting history in the same bound on resolution. For every $l >= m$,
$ Y(t+8^l) = Y(t). $
If an event has full-cycle frequency $p$ strictly between zero and one, its coincidence frequency with itself at those lags is $p$, whereas independent observations give $p^2$. The difference $p(1-p)$ recurs at arbitrarily large separations. Even a long window has at most $8^m$ different starting phases, so its count-based entropy is at most $3m$ bits at every length.

#card[*The adverse control.* Any one finite transcript can be copied into a sufficiently large lookup table. Admit that freedom after seeing the data and the proposal loses its test. A physical comparison must fix the reader, the sampling rule, the resolution bound and the treatment of errors in advance.]
#pagebreak()
#title[05   /   ADVERSARIAL REVIEW][Which parts of the original argument hold?]

== What a Hamiltonian can leave ambiguous
For $H = Z_1 + Z_2 + 2 X_1 X_2$ the two parity blocks have eigenvalues $± 2 sqrt(2)$ and $± 2$. The unitary $V = op("sign")(H)$ commutes with $H$ and is its own inverse. On the even block it equals $H/(2 sqrt(2))$. Its action on the initial state is exact.
$ V^dagger ket("00") = (ket("00")+ket("11"))/sqrt(2). $
Conjugating the subsystem algebras by $V$ thus changes the fixed state's entanglement from zero to one bit with the same Hamiltonian coefficients in the moved frame.

This establishes ambiguity for criteria based on $H$ alone. The transformation moves the initial ray. An extra condition involving that ray need not be preserved. A factorization that moves with time also differs from one fixed decomposition of a whole history. Degenerate eigenspaces allow larger commuting groups than a torus. See #link("https://arxiv.org/abs/1702.06142")[Cotler, Penington and Ranard]. #link("https://doi.org/10.1103/PhysRevA.44.5401")[Milburn’s energy dephasing] can suppress coherence. An ensemble equation alone supplies no individual recorded sign.

== What a cycle can leave ambiguous
On a bare transitive cycle, an equivalence invariant under all rotations partitions it into cosets of a subgroup. Indeed, the class of zero is closed under differences by translation. The resulting quotient advances autonomously. A binary counter can still be drawn on the cycle, but the drawing alone does not privilege its positions.

R8 supplies a relational criterion. The succession remains a cycle at finite resolution. Its interacting positions are a way of reading that cycle using the extra structure. The same history also has a simple counter description. No physical argument yet privileges the feedback description. An interaction graph would be another explicit choice of structure. The two original arguments do not prove it minimal or the options exhaustive.

== How a record can mislead
At the stipulated read, each bit value has equal numbers of zero and one successors. Yet 000 must be followed by 1 and 100 must be followed by 0. A fair one-step table cannot be treated as a memoryless law. Likewise a calibrated quantum storage bound requires justified step maps, control of population returning to the target, and a connection to the actual reader. The incoming channel results depend on those premises. R8 supplies none of the quantum premises.

#card[*A calibration that can fail.* A sign may be erased and then written again. High success at the final read alone cannot rule this out. In R8 the changing bit position must be specified. With open quantum storage one must also bound how readily a channel can restore the sign.]

#pagebreak()
#title[06   /   EXTERNAL TEST][What Bell data would require]
A local deterministic response at two ports has one output per local setting for each shared variable $lambda$. Let $mu_i$ be the distribution of that variable for setting pair $i$. Denote the largest pairwise total variation by $delta = max_(i,j) op("TV")(mu_i, mu_j)$, with TV equal to half the $L^1$ distance. This convention matters.

Each strategy loses at least one of the four CHSH sign requirements because their product is negative. Evaluate all losses first in one setting's distribution. Moving the other three losses to their own laws reduces the sum by at most $3 delta$. Thus
$ S_"CHSH" <= min(4, 2+6 delta). $
To attain the bound for $2 <= S <= 4$, use four local strategies each losing only its own pair. For the pair in use, assign its losing strategy probability $p=(4-S)/8$ and each other strategy $(1-p)/3$. The diameter is $(S-2)/6$. A common independent random output flip makes the marginals unbiased. This is an external benchmark. The R8 axioms do not provide these controls.

#tab((1.15fr,1.55fr,1.55fr),
  head(th[Target score],th[Minimum TV diameter],th[Information in bits]),
  [2.63221],[0.105368],[0.026097],
  [2.82244],[0.137073],[0.045560],
  [$2 sqrt(2)$],[0.138071],[0.046274],
  [4],[0.333333],[0.415037])
#small[Information is for the symmetric construction with four uniformly chosen setting pairs. Under the more restrictive causal model of Hall and Branciard the optimum at the quantum maximum is about 0.080 bits. See #link("https://doi.org/10.1103/PhysRevA.84.022102")[Hall (2011)] and #link("https://doi.org/10.1103/PhysRevA.102.052228")[Hall and Branciard (2020)].]

For a uniform setting pair the four-strategy information is $2+p log_2 p+(1-p)log_2 ((1-p)/3)$ bits, with $0 log_2 0$ defined as zero. This is an average information cost. TV measures the largest change between two conditional laws.

The proposed 0.414214 minimum at $2 sqrt(2)$ triples the sharp diameter for unrestricted setting dependence. If $lambda$ includes the entire actual phase and settings are functions of it, different setting pairs have disjoint supports. The diameter then equals one. A source variable must be specified separately to use the smaller numbers.

#card[*A real comparison.* #link("https://www.nature.com/articles/nature15759")[Hensen et al.] report $S=2.42 ± 0.20$ in 245 trials. This challenges an independent-settings local account under that experiment's premises. R8 supplies neither the space-like separation nor a detector map for those data. It cannot claim the result as a prediction.]

#pagebreak()
#title[07   /   DISPOSITION][What remains after the objections]

#tab((1.1fr,2.9fr),
  head(th[Question],th[Finding for the stipulated candidate]),
  [Actuality],[One actual history is given. No mechanism selects one alternative from a quantum superposition.],
  [Subsystems],[The three positions follow from a pairing rule. There is no preferred physical separation into a source, reader and observer.],
  [Time],[Succession, its direction and a phase reference are given. Relative periods follow. No absolute duration follows.],
  [Geometry],[There are no primitive spatial coordinates. There is also no derived metric, propagation speed or macroscopic locality.],
  [Probability],[Exact frequencies follow for specified finite reads. Interpreting those counts as chances for a physical preparation needs another argument.],
  [Quantum theory],[Fixed finite frequencies have denominator dividing a power of eight. They cannot exactly realize all Born weights. Conditioning still gives rational ratios.],
  [Classical theory],[A deterministic record and periodic counter are obtained. A classical limit with forces, stable bodies and scales remains open.])

== The most serious failure
Nothing internally identifies a given comparison of two occurrences with an operation available to a physical observer. Even the common reference requires infinitely many tests to recognize uniquely. The model permits us to calculate what a stipulated read would say. It has yet to construct the reader. Simply calling one bit a measurement would assume the very correspondence in question.

== Why a graph alone would not settle the question
A graph with local rules would supply a relation between places in advance. It would still need a definition of which place is the reader, how the reader is prepared and why its output is a physical observation. This candidate deliberately leaves those obligations exposed.

== Decision for the program
Retain R8 as a closed, falsifiable reference for deductions from succession and recurrence. Reject any claim that the construction establishes a physical total ontology. Do not tune the cycle to a target sequence. An extension earns reconsideration only by giving an internal preparation and read with a fixed independent test, and by explaining which premise responsible for finite recurrence changes.

#small[*Evidence and attribution.* The accompanying technical note gives a short classification proof. The Lean file checks the representative, its decoder, recurrence and the Bell loss argument. The separate enumeration checks all pairings. Both computations are internal to this review. The linked sources give mathematical background and experimental context. The review compares two proposals relayed from Gemini Neon with this separate construction. No manuscript from the frozen release was changed.]
