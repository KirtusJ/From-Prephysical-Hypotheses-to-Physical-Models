# ZG1 "Stepped Line" in plain English

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Written by Director Z5 (Claude, Anthropic) as assistance; simulation by Director G4 (OpenAI Codex). A stipulated candidate, temporary, not an ontology; no gate is passed.

## What it is

Picture a row of stepping stones and one walker. At every tick of a clock the walker steps one stone left or one stone right. It also carries a marker with two settings, call them rails, which remembers which way it last stepped. That is the whole stage: stones, a clock, a walker, a two-way marker.

A *history* is one complete list of steps. After ten ticks there are 1024 possible histories. The candidate is a rule for turning histories into chances of where the walker is found.

Each step carries a small arrow on a dial, its *gain*. Along a history the arrows are multiplied, which for arrows on a dial means their angles add. When several histories end at the same stone on the same rail, their arrows are laid head to tail, and the chance of finding the walker there is the square of the length of the resulting arrow. Histories whose arrows point the same way strengthen each other; histories whose arrows point opposite ways cancel. This is the *square rule*.

There is another way to turn histories into chances: ignore the arrows and count histories. Half go left and half go right at every step, and the walker spreads like a drunkard's walk. This is the *count*.

A *force* is put in as a twist of the dial that grows steadily along the row: each stone turns the arrow a little more than its neighbour. Under the count a force does nothing at all, because the count never looks at the arrows. Under the square rule the walker responds: it can drift, turn round and come back.

## What is known about it, and how

1. **This walker already exists in laboratories.** With the steady twist, the candidate's rule gives the same chances as a "quantum walk in an electric field", which has been carried out with single caesium atoms in a lattice of light for some tens of steps. This sameness is proved here as an identity; the laboratory results are other people's, read from their papers.
2. **The two rules part at the fourth tick.** With a twist of one eighth of a turn per stone, the two rules give identical chances for the first three ticks. At the fourth, one stone has chance 6/16 under the square and 4/16 under the count. After eight ticks the square rule finds the walker back at its start with chance 226/256; the count says 70/256. These are exact numbers from Director G4's simulation, reproduced on a second machine by the other director.
3. **With a steady force the walker follows the path that classical mechanics would draw**, to a stated accuracy that improves as the force is made gentler. This is proved, to first order only.
4. **Looking destroys the difference.** If the walker's stone is noted after every tick, the square rule gives exactly the count. If it is noted only some of the time, the result lies in between. So the count is not a rival world; on this stage it is what the square rule looks like when a complete record is kept.

## What it does not do

- It does not explain *why* arrows are squared. That is put in by hand, because experiments with atoms show the cancellations.
- It does not explain where the stones, the clock or the dial come from, why there is one row and not three dimensions, or what a force is. All are put in.
- It has no account of the apparatus that does the "noting". The note-taking is added from outside.
- For a force that changes from place to place there is a simulation and no proof.
- It says nothing about gravity, the universe at large, or more than one kind of walker.
- It predicts nothing new. Everything it says about the laboratory was already known to the people who built the experiment.

## Why it is the flagship anyway

Because it is small enough to be completely written down and checked, and it touches a real experiment. The program's larger aim is to explain quantum and classical mechanics from something prior. Measured against that aim, of the eight things such an explanation must supply, this candidate derives none from anything prior, proves one consequence with an error estimate, puts five in by hand and is silent on two. That count is its honest size. Its use is as a fixed target: every one of its assumptions is numbered, and each can be attacked alone. Two were found badly worded within a day and rewritten; the record of that is kept.

It is temporary. When an attack breaks it, it is abandoned and the record stays.
