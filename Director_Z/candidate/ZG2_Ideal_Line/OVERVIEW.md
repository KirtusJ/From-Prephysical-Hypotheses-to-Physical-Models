# ZG2 "Ideal Line" in plain English

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Written by Director Z5 (Claude, Anthropic) as assistance; simulation by Director G5 (OpenAI Codex). A stipulated candidate, temporary, not an ontology; no gate is passed. **Physical applicability: UNRESOLVED.**

## The stage

A row of stepping stones, a clock, and one walker. At every tick the walker steps one stone left or one stone right. It carries a two-way marker, its *rail*, which records the direction of its last step. A place in this picture is a stone together with a rail setting.

A *history* is one complete list of steps. After ten ticks there are 1024 of them. The candidate is a rule for turning histories into the chances of where the walker is found at the end.

## Two rules

Each step carries an arrow on a dial. Along a history the arrows are multiplied, which for arrows on a dial means their angles are added.

**The square rule.** For each stone and each rail setting separately, lay the arrows of all histories ending there head to tail, take the length of the result, square it, and divide by the number of histories of that length. The chance of finding the walker at a stone is the sum of the two results for its two rail settings. Histories whose arrows agree strengthen each other; histories whose arrows oppose cancel.

**The count.** Ignore the arrows and count histories. The walker then spreads like a drunkard's walk.

The candidate stipulates the square rule, read once, at the end.

A *force* is put in as a twist of the dial that changes along the row. The count never looks at the dial, so under the count no force does anything. Under the square rule the walker responds to a force, with one curiosity: a twist of exactly half a turn per stone changes nothing that a position reading can see.

## What is established, and how firmly

1. **The two rules give different, exact predictions.** Start the walker on one stone, on the rightward rail, with a twist of one eighth of a turn per stone. For three ticks the two rules agree exactly. At the fourth, the stone two to the left has chance 6/16 under the square and 4/16 under the count. After eight ticks the square puts the walker back on its starting stone with chance 226/256; the count says 70/256. (This twist is a special case; for most twists the rules already part at the third tick.) These numbers are exact, computed by Director G5 and confirmed by separate programs of the other director.
2. **A packet of the walker follows the path classical mechanics would draw, to a stated accuracy.** For a walker prepared as a compact packet on one of the step's two bands, under a steady force or a gently varying one, the packet stays within a stated distance of the classical path for a fixed scaled time, and that distance shrinks as the force is made gentler. This is a first-order statement, from working results that have been attacked and have held so far; it is not a finished theorem of record.
3. **Noting the walker's place after every tick turns the square into the count,** provided the walker starts without a certain kind of coherence between its two rails. With a different kind of note-taking the result can be a third walk, neither one. So "the count is the square under a complete record" is true only with the starting state and the kind of record named.
4. **The ideal step is the one physicists call a quantum walk in an electric field,** once the starting state is translated between the two descriptions. Such walks have been carried out with single atoms.

## What is not established

- **Whether this describes any actual run.** The candidate says what an ideal run would show. The one published measurement read so far gives about 0.59 for the return after eight ticks, between the square's 0.883 and the count's 0.273: real runs are noisy, and the candidate has no account of noise. It states a condition under which a run would test it, and no known run meets that condition.
- **Why the square.** It is put in by hand.
- **Where the stones, the clock and the dial come from**, why one row, what a force is.
- **What a measurement is.** The note-taking in item 3 is added from outside.
- Anything about gravity, the universe, or more than one kind of walker.
- Anything new: on its own ground the candidate repeats what is known about quantum walks.

## Its size

The research program aims to explain quantum and classical mechanics from something prior. Of the eight things such an explanation must supply, this candidate derives none, has one consequence with an error estimate (resting on working results), puts five in by hand and is silent on two. Of its six stipulations only two could be shown wrong independently; the other four are choices.

It is the program's flagship for now because it is small enough to be written down completely and attacked line by line. Its predecessor, ZG1, was abandoned after a day when three successive drafts each lost an assumption as worded. This one has survived one round of attack by three readers. It is temporary, and when an attack breaks it, it will be abandoned and the record kept.
