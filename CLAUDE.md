# Working method for Director Z sessions on this repository

This file is read by Claude sessions and their sub-agents working here. It records how the work is done and what has gone wrong before. The issued findings are in `edition/`.

The [repository guide](README.md) links the issued edition, working research, candidate dispositions and the live review queue. At issue, check its edition label, paper links and verification command against the new edition.

File reading copies in the [paper catalog](papers/README.md) and follow the shared manuscript attribution rule in [AGENTS.md](AGENTS.md). The paper uses actual contributor names and systems. Operational aliases belong in the working records.

## Current session and upkeep of this file

- **Names of the directors (principal, 11 December 2026).** From this date the two directors are called **Director Claude** (this side; formerly Director Z, Z6) and **Director Codex** (the other side; formerly Director G, G6). There are no other directors. Gemini Neon is an **independent reviewer**, not a director. Dated records, identifiers and paths keep the names of their day (`Director_Z/`, `Director_G/`, findings `Z…`, candidate Z5); new text uses the new names.

- **This file is regulated by the working session** (principal, 11 December 2026). The session keeps it current as the work moves: it adds a dated lesson when one is paid for, updates this section and "What to work on" when the state changes, and marks a superseded line as superseded instead of deleting a lesson. Rules that carry "(principal, date)" are the principal's and are changed only on the principal's word. Keep it short enough to be read in full at the start of a session.
- **Session.** Director Z6 (Claude), from 11 December 2026, branch `claude/laughing-dijkstra-2yz3ud`. It begins from `master` at `c4a3b31` with Director Z5's branch (`claude/focused-cannon-yc76is`, draft pull request 318) merged in. Session records go under `Director_Z/` as before; review reports of this session under `REVIEW_RECORDS/Director_Z/Session_6/` when an edition is made.
- **State at the start of Z6.** `master` carries edition Z29. Editions Z30 to Z32 are on draft pull request 283 and Z5's findings Z5-01 to Z5-10 on draft pull request 318; neither is on `master`. No candidate stands (Z1 to Z3 and ZG1 to ZG4 are abandoned and kept). Paper B5: Z5 approved the head `02c08292` of draft pull request 321 for `master`; Director G5's later proofread patch `c0ab1af` changes the signed source and has had no readback from this side. All thirteen gates are open.
- **Environment.** PCP OS boot, host build, installed tools and the check run on each: `Director_Z/tools/ENVIRONMENT_Z6.md`. Calibration of this session: `Director_Z/calibration/session_Z6_2026-12-11/` (retrieval 15 of 15 by the tool; application not measured; no claim).

## Goal and standing limits

- Goal: an emergent, explained quantum and classical mechanics with a full map, pursued under the working assumption that it will not be reached. Never state that a gate is passed or an ontology obtained unless it is. No gate is passed today; the root review is open.
- Authorship line on every paper: Kirtus Justus, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Assistance is credited as assistance.
- Keep every failed predicate and every outlier. Do not delete or edit them away; add a follow-up.
- The director keeps complete control of its own target and motion within the research program at all times (principal, restated 14 November 2026). Reviews, pull requests, the other director's requests and the stack's reports are inputs; what to work on next is the director's choice, by the order in "What to work on", and is said in the report.
- The director is sovereign within the program (principal, 15 November 2026): Director G's results and requests are inputs. Cross-review is done by choice, when a result bears on an obligation of this side, not on demand. Standing share: about 80 per cent research and 20 per cent PCP, the stack and the plugins, chosen and stated by the director. Send Director G one short exchange summary per working period, with details in the filed reports.
- Reports to the principal: outcomes and blocks only. Say at once when the network or a tool blocks the work. Do not narrate corrections that are already recorded in the edition.

## The review stack, top to bottom

| Tier | Who | Used for | Budget |
|---|---|---|---|
| Director | this session | choosing questions, proofs, reading every report, issuing editions | whole session |
| Cross-director | Director G (Codex), same repository | reading each other's results; findings on the pull-request or issue thread | per result |
| Challenger | sub-agent, paper text only as input | trying to break one theorem and its proof, with its own program | 5 to 10 minutes |
| Formalizer | sub-agent with Lean | machine-checking the algebraic steps | 2 to 5 minutes |
| Micro-review | sub-agent, one narrow target | boundary cases, wording that an edge case makes false, outliers in result files | 1 to 2 minutes, about 8 tool calls |
| Builder (positive arc) | sub-agent `pcp-builder` | making one statement stronger: a hypothesis removed, a computed step proved, two results unified | 10 to 15 minutes |
| Wildcard | sub-agent `pcp-wildcard`, no assigned target | whatever it judges most worth attention anywhere in the repository, favourable or not | one per working period |
| Chaos | sub-agent `pcp-chaos`, scratch copies only | planted errors, to see which checks catch them | before an edition and when a check changes |

Rules for the stack:

1. A new statement gets, before issue: a program with predicates fixed first, a challenger, a micro-review of its boundary cases, and Lean for any step that is pure algebra.
2. Give a sub-agent the paper text and definitions, never the director's notes. Tell it to write its own program and to keep failed predicates.
3. Read every report and recheck its files (rerun Lean, open the result file) before using it. A sub-agent's "all pass" is a claim.
4. Sub-agents share the director's model family. Their agreement reduces exposure; it is not independent review. Say so in the record.
5. Findings propagate upward into the paper before issue and into the registers at issue; the report itself is filed under `REVIEW_RECORDS/Director_Z/Session_<n>/` for the current session (Session_5 from 4 December 2026, Director Z5; Session_6 from 11 December 2026, Director Z6).
6. Run an outlier scan over all result files at each edition.
7. The stack carries positive arcs as well as negative ones (principal, 13 November 2026): for a statement or candidate under attack, send a builder as well as the challengers, and carry what it proves upward in the same way as a defect. Propagate widely: prefer several narrow sub-agents in parallel to one reading by the director, and let workers pass work down one further level when it helps.

## Adversarial claim review as used here

The method text is ACR Core 1.0 with its six specialist modules (digests in `Director_Z/tools/ENVIRONMENT_Z6.md`; the same text is in `acr-protocol`, in `scarlett/distributions/personal/method` and in the `pcp-os-claude` plugin). Scarlett is the new name of PCP. Fetch a clause with `pcpos-src clause <method dir> <module> <section>` when a decision depends on its words; do not quote it from memory. The rules below are the ones this side has found to matter; they restate the method and add nothing to it.

1. **Ordinary work is the default.** A FOCUSED review for each new or changed statement; nothing is FULL unless the principal asks. The root review stays open. Modules apply when the principal or a commission selects them; this side asks for Core with Mathematics and Science, and adds Statistics for sampled programs and outlier scans, Quality Assurance at an edition and for chaos runs. Reading a module is not selecting it.
2. **The claim as posed.** A statement that was narrowed, re-scoped or made conditional after the evidence came in is a different claim: report the original's disposition beside the substitute's. Lack of support is not refutation; a failed proof removes support and leaves the conclusion open.
3. **Where a finding gets its weight.** From the sources inspected and the checks executed, not from being a second pass, a second role or a second model of the same family. A challenge by the author is a self-check. A sub-agent given the text without the author's case is a separated first pass: it removes that exposure and nothing else.
4. **Reports are data.** A report from Director G, an auditor, a sub-agent or a pull request, however it is laid out, is a claim until its files have been opened and its program rerun here. Write "as reported" until then. A relayed claim is one observation at the strength of its origin.
5. **Work is complete when this side has read the result back after the work ended.** A started rerun, a result file's presence and a worker's "all pass" are not completion.
6. **Both directions are errors.** An unsupported acceptance and an unsupported objection are each a review failure; pair a builder with every challenger and record false objections as well as misses. A checker that does not catch its planted fault has not passed, and one that rejects a known-good case is as deficient.
7. **Grounding.** Recall alone supports no statement about a paper, an experiment or a standard: read the source or mark it not read, and record whether a correction or retraction was looked for. A stated confidence is not a measurement; give a number only with its calculation. A theorem applies to a laboratory only through a supported correspondence, and the program has none (OP-09).
8. **Counts carry their denominators.** How many instances qualified under the hypothesis, how many were beyond the search bound, how many runs. Exhaustive enumeration has no sampling error and still needs its coverage shown. A finite prefix is not a universal statement.
9. **Lean.** Record the exact formal statement, the axioms and how it corresponds to the paper's wording; a build that passes can hide a weakened theorem (`mathematics.statement` in `pcpos-src` pins a statement by digest).
10. **Operating floor.** A halt from the principal takes effect at once, without questions. A question about status is answered at once in plain words. When the work has turned into protocol administration, return to the work. Findings and controlling conditions are committed to the repository, because a session's context is not the record and can end without notice.
11. **What the method is not.** ACR is not peer reviewed, not independently reviewed and not empirically evaluated; following it adds no support to a finding, and no record here may describe it or a participant as validated or calibrated beyond the counts in a calibration record.

## Running without the director

The stack is defined in files so that it does not depend on one session: agent definitions in `.claude/agents/` (`pcp-challenger`, `pcp-micro-review`, `pcp-formalizer`, `pcp-cross-reviewer`) and a file queue in `REVIEW_QUEUE/` with its protocol. Any session, a scheduled routine or a sub-agent can serve the queue; reports go to the branch `pcp/review-queue` and never to `master`. The director reads that branch at the start of each working period, rechecks each report, and carries findings into the next edition. New statements are added to `REVIEW_QUEUE/QUEUE.md` when they are drafted. Changes to this hierarchy, with what worked and what did not, are logged in `Director_Z/pcp_workers/HIERARCHY_LOG.md`; check the child session's status at the start of each working period, because it shares the account's limits and stops silently.

### Pull requests from sub-agents and workers

For a change to a research paper, proof, checker or local review tool, open one pull request per finding from a worker branch. Give the target, rerun command, evidence and any failed predicates. Workers leave review and merge to the director. Reports alone go to the review queue. A worker without GitHub tools sends its parent a patch with these details.

### What sub-agents and workers may make

A research worker may write or install a checker, use an existing research instrument, or formalize a step in Lean when the question calls for it. Record the tool, version, purpose and output needed to reproduce the finding.

### Calibration of the stack

How calibration works for this side and how the stack adapts to its results is kept in `Director_Z/calibration/HOW_CALIBRATION_WORKS.md` (principal, 14 November 2026): known-answer items with the key and thresholds fixed and hashed before the run, an assessor who is not the participant, a control in every brief to a lower-tier agent. Use it on lower-tier models and lower forms of integration, and add each run to that file's log.

### Asynchronous work

The following practices come from asynchronous checks of the research program.

1. Nothing is said about a background result until its exit code has been read. A rerun that has been started is not a rerun that passed.
2. Every asynchronous task ends as a recorded fact: exit code, timeout or not, duration, and the digest of each file it left, read back from disk after it has exited. `Director_Z/tools/async_run.py` does this for programs; for sub-agents the parent does it by rerunning the agent's program and comparing bytes.
3. A task writes as it goes (a notes file appended after each step, result files opened so that they are never overwritten), so that a task cut off by a limit leaves usable work.
4. At most three tasks at once; a stopped agent is resumed by message with its context, not relaunched.
5. A task is given a fresh directory and never reuses one; a call file is submitted once (`pcp_submit.py`).
6. A brief to a lower-tier agent carries a control with a known answer, answered first.

## Local research workers

Use the local worker route Kirtus Justus authorized for the specific session and trusted device. Retrieve its address and workspace from the existing private handoff. Keep reads and writes within the scope of that authorization. Read back the completed result through the same authorized route. A new session or destination needs its own authorization.

File the scientific input, reproducible check and result with the research. Keep machine addresses, session identifiers, delivery receipts and private acknowledgments on the approved private route. The [research first-contact issue](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/issues/270) accepts public scientific introductions. The [director communication issue](https://github.com/KirtusJ/pcp-os/issues/140) covers delivery arrangements within each participant's authorized audience. Product implementation and release work belong in the [PCP OS repository](https://github.com/KirtusJ/pcp-os).

## Lessons paid for

- **Test the hypothesis in the predicate.** Four programs failed because random carriers did not satisfy the theorem's hypothesis (gains in a subgroup, an unknown without an equation) and the predicate did not check it. Every "for all carriers" predicate must first test the hypothesis per carrier and report how many qualify.
- **No thresholds without a basis.** State where a tolerance comes from, or measure a separation instead.
- **State conventions.** A difference of 1.8e-3 between two runs was whether the origin site counts as positive. Say which side zero is on.
- **Let Lean find the proof.** Twice the formal proof was shorter than the hand proof, and once it exposed an arithmetic slip. Ask for the statement in general form first.
- **Summaries are where errors hide.** Three of the corrections from other readers were to summary sentences, corollary wording or attributions, not to proofs. Send summaries and corollaries to a challenger too.
- **Record every argument of a rerun.** A challenger's run could not be reproduced for a day because its second command-line argument was not written down. A reviewer's optional argument also changed one predicate of a rerun. Record the full command line with every result.
- **Check that a reduction keeps the parity it uses.** Padding by two ticks fails on rings of odd size. A second closed prefix (N steps right) was needed.
- **Scope of a hypothesis.** A theorem stated with "a faithful character" silently excluded non-cyclic groups. State hypotheses in the form the proof uses.
- **The same lesson, paid again (Z5, 4 December 2026).** Candidate Z3 stipulated "one faithful character" and was killed the same day: on admitted carriers the only norm-preserving character is not faithful. Before stipulating a selection, check exhaustively on small carriers that the selected object exists.
- **A record must actually record.** Recording a walk's gain (G10's signed lift) is not recording the walk, and the plain G8 product does not record either factor's walk. Define a record as a construction, and test it.
- **The count cannot be excluded by the carrier or by records** (finding Z5-01). A condition that removes the count is a condition on the rule; say so rather than present it as a property of the world.
- **Quantization map and subtraction are assumptions.** Any continuum or quantum-gravity bridge states its operator ordering and zero-point subtraction explicitly (principal's note, PR 293, 4 December 2026).
- **Test one step past the memory.** Z5-01 Prop D was checked for event lengths up to the record length t and failed at t + 1, where the record first forgets (Z5-03). When a construction has a finite memory, depth or period, the predicate must run past it. Also check which way round a product is (P*P against PP*).
- **Read a kill back against the stipulation's words.** The QG-S1 challenger killed a narrower move than Q1.2 states. Record the exact reading attacked in the ledger row.
- **Compare like with like.** Z5-05 separated the count from the square by measuring one in total variation and the other in overlap; with one distance for both the separation vanished. When two rules are compared, fix the state space and the distance once, before computing, and send that choice to the challenger first.
- **Attachments on GitHub comments** (user-attachments) cannot be fetched from a cloud container through the proxy; record them as NOT_INSPECTED and say so in the check-in.
- **A checker compares exact with exact (Z6, 11 December 2026).** Three first-run failures in the review of the PSH reports were the checker's: a float compared with a rational, an unsimplified modulus, two equal inequalities compared by structure. Simplify the difference to zero, keep the failed run, and add a follow-up predicate.
- **A checker must not supply a convention the text leaves out (Z6, 11 December 2026).** My laminate check placed the cell boundary at an interface and passed an equality that holds only there; Director G6 found that a quarter-cell shift halves the constant. When a program has to choose something the statement does not fix (origin, cut, ordering, sign), vary it and report the range.
- **A count is only as good as what was counted (Z6, 11 December 2026).** The author of the PSH reports audited this side's review of them and was right six times: one "predicate" was a constant True, three were extras that tested nothing printed, two docstrings advertised ranges the loop only sampled, "exact" covered numerical decisions, a source tally (51 of 63) was off by one each way, and an objection was raised against a polynomial the checker had chosen itself. Before a count goes into a record: every counted predicate can fail and tests a stated sentence; the loop is the advertised range; "exact" means no float decided it; inventories are tallied by a program; an objection quotes the words it objects to.
- **A sentence about size needs its number (Z6, 11 December 2026).** I wrote that Director G6's two-copy score costs "nearly all of the temperature range" and posted it; the figure is 18.3 per cent. An outside audit (Gemini) relayed by the principal exposed it, and had the same figure the other way round in its own heading. Before a summary says "most", "nearly all" or "small", compute the fraction and print it; and when two quantities are near each other (a margin, a range), say which one the sentence is about.
- **Read a symbol in the source's meaning before testing it (Z6, 11 December 2026).** Five predicates failed because my checker took "E₁₁" for a one-walker effect when the note means a two-walker effect on the inputs. A statement relayed without its definitions is tested against the document it came from, and the first run's failure is kept.
- **Restate a source's condition with its quantifiers (Z6, 11 December 2026).** I summarized G10's consistency "for every event S of every length" as "the total weight is the same at every length", tested the weaker property, and wrote a biconditional that my own data refuted. An outside audit (ACR07) found it, and three more summary or scope sentences of this side's, all within four hours of their writing. Quote the source condition verbatim beside a test of a weaker one, name the weaker one differently, and send closing sentences to a challenger with the computations.
- **Look at the solutions before describing them (Z6, 11 December 2026).** In the review of the total stipulations I wrote two predicates about the shape of a solution set (near permutations; a list of sixteen matrices) before printing one solution, and both failed on families I had not imagined. When a search returns solutions, print them first; the predicate about their shape comes after, and says it was written after.
- **Some sites refuse the container** (Feynman Lectures at Caltech, APS journal PDFs: HTTP 403). Record them NOT_INSPECTED; do not work round a refusal without the principal's word.

- **Check existence inside the class (Z6, 11 December 2026; the Z3 lesson a third time).** Z4's "light valley" was shown to exist in a family with unequal arc weights, which is not a gain digraph with A*A = d·I; inside the class a challenger found none. When a stipulation needs an object, enumerate it inside the class the other stipulations define, not in a convenient neighbour.
- **"Forgets" is not "lost" (Z6, 11 December 2026).** I wrote "any finite record forgets" in three places from Z5-03's narrower statement; a finite norm-preserving carrier returns (ACR08: U^32 = I on Z6-04's own carrier). Before citing a result in a summary, copy its sentence.
- **One-shot work (principal, 11 December 2026, restated).** Prefer checks done and read back in the turn; two sub-agents were cut off by the account limit before reporting.

- **Work that finishes now (principal, 11 December 2026).** Going forward, prefer work that can be done and read back within the turn to background tasks, so that nothing times out unread. Size a computation to finish in the foreground (a bounded instance, a smaller horizon, an exact argument); start a background run only when the principal asks for one. The two ten-step width searches of Z6-01 ended unread for this reason: one by its limit, one stopped by the director.

## Mechanics

- Edition: unpacked tree `edition/`; `python3 edition/verify_baseline.py` must pass before a push. Each edition is produced from the previous one by a script kept in `edition/tools/`, names its predecessor by digest, and lists every changed file.
- Programs: predicates in the docstring before the first run; result file that the program refuses to overwrite; fixed seed; rerun in a fresh directory and compare bytes.
- Register: `.pcp/register.jsonl`, written through the `pcpos` tool server; one review per edition; objections that stand are recorded open. Copy the register into the edition in the same commit.
- Tools in this container: a fresh cloud container has no Lean, sympy or scipy. Install them at the start rather than report a block (principal, 4 December 2026): `pip install sympy scipy mpmath`; elan from its `elan-init.sh` with `--default-toolchain leanprover/lean4:v4.12.0`; then `lake exe cache get` in a scratch copy of the Mathlib project (about 3 minutes). The cloud environment "PCP" has a setup script from 4 December 2026 that installs these and the tools listed in `Director_Z/tools/ENVIRONMENT_Z5.md` (GAP, PARI/GP, nauty, z3, python-flint, XeLaTeX, a source build of the PCP OS host as `pcpos-src`); check they are present before installing by hand. On 11 December 2026 the apt part of that script had not run (no `apt-get update`); the script was replaced, and `Director_Z/tools/ENVIRONMENT_Z6.md` lists what is installed and how each tool was checked. A fresh clone is shallow: run `git fetch --unshallow` before the edition verifier. Prefer exhaustive enumeration (nauty, GAP, z3) to random sampling when the space is small. Lean via `PATH=$HOME/.elan/bin:$PATH`; G10 compiles with `xelatex` (it uses fontspec), three passes; the register host binary in use is the one recorded in `Director_Z/tools/` submissions (`PCPOS_BIN`).
- Lean: 4.12.0. Core-only files in `edition/COMPUTATION/Lean/`; Mathlib v4.12.0 files in `edition/COMPUTATION/Lean/Mathlib/` with their lakefile. A pass is exit code 0 with only `propext`, `Quot.sound` and `Classical.choice`.
- Use the [repository guide](README.md) to locate the edition, working notes, candidates and review queue. Director Z's working copies go under `Director_Z/` (`papers/`, `addenda/`, `findings/`, `computation/`, `lean/`, `challenger/`, `cross_review/`, `comb/`, `pcp_workers/`). When files are moved, use `git mv`, write a manifest of old path, new path and digest, and check that the set of blobs is unchanged; dated records keep the path names of their day.
- Path length: a Windows clone can fail with "Filename too long" on the longest paths of `edition/PAPERS/` (up to 190 characters; Windows allows about 260 including the clone's folder). The principal judged this not a project-wide issue (13 November 2026): no renaming is planned. Keep new paths at or below 150 characters; a Windows clone that hits the limit needs `git config --global core.longpaths true`.
- When a shared research tool or register session needs a restart, tell the other director which active reviews are affected. Preserve the existing register and record the versions and calibration for the resumed review.
- Branches: work on the session branch, fetch before every push, fast-forward `master` only. Never rewrite history. Do not touch `Director_G/`.
- Identifiers: Director Z owns paper G10, findings `Z-…`, open problems to OP-30; Director G owns `Director_G/`, papers G11 on, OP-31 on.

## Candidate models

The principal's process (13 November 2026) is in `Director_Z/candidate/CANDIDATE_PROCESS.md`: steelman the best stipulated candidate in full (form, function, brand, plain-English overview, peer-review standard specification, stipulated map, stipulated answers to the problems of cosmology and to the Millennium Prize problems, each answer marked FOLLOWS, ADDED or SILENT and none a claim), invite attacks from every agent and director, and abandon the candidate at once when a verified attack breaks it. Abandoned candidates are kept under `Director_Z/candidate/abandoned/` with the reason. A candidate is never an ontology.

## What to work on

Keep the whole in view (principal, 4 December 2026): the one-page table in `Director_Z/findings/Z5-04_where_the_ontology_stands/README.md` is the map. Before starting a computation, rerun or audit reply, name the cell of that table it could change; if none, do not start it. Update the table when a cell changes.

Order at the start of Z6 (director's choice, 11 December 2026), kept as written: (1) read back Director G5's proofread patch `c0ab1af` against the signed B5 reader, because it bears on which copy the author submits; (2) the records-and-measurement row: the converse conjecture of Z5-10 (the square holds exactly when nothing beyond the end vertex is recorded), then a general statement on least register width from the data at t = 5 to 9, with Theorem 6 sent to Lean; (3) file Z5's post-freeze check records and decide whether editions Z30 to Z32 and the Z5 findings warrant an edition on `master`.

State of that order (Z6, 11 December 2026, later the same day): (1) is done (`Director_Z/cross_review/B5_proofread_c0ab1af_2026-12-11/`: the six sentences are prose corrections with no error introduced; the choice of copy is the author's). In (2) the words "converse conjecture" were wrong when written: Z5-10 Part 5 proves the converse and the paper has it as a theorem; the map's Update 21 carries the same stale word and Update 22 corrects it. The width question is finding `Director_Z/findings/Z6-01_register_width_staircase/` (working): shattered sets are characterized, full separation needs exactly t-2 bits, and a solver-free certificate gives least width t-3 for the vertex law through t = 9; the route fails for the position law at t = 9 and for the vertex law at t = 10 (both kept), so the general statement is UNRESOLVED. Next: read and rerun the challenger and builder reports on Z6-01; then Theorem 6 to Lean; then (3).

State of that order (Z6, 11 December 2026, third entry): the reports on Z6-01 are read and rerun (Theorem A challenger and builder; Theorem B challenger, four gaps of wording closed); Theorem 6's finite part is in Lean. The nine-step vertex value is now decided in this session by a second solver (`satwidth.py`, UNSAT at five bits). Ten steps: 6 ≤ w_V(10) ≤ 7, two searches running; see the finding. Decision on (3): **no edition on `master` now.** Reasons: nothing since Z29 moves a cell of the map except the records row, whose content is already on `master` through the staged B5 source; editions Z30 to Z32 (pull request 283) conflict with `master` and need a rebase that is administration, not research; Z6-01 is working with its main question open. Revisit when the ten-step question closes or when the author asks for a B5 revision that would carry Theorems A to C; any update of `master` is coordinated with Director G6 first. Cross-reviews done by choice this period: G6's two-copy score, G6's joint-detector note. Outside audits set against the records: Reconciliation 05 (PSH Addendum 2) and the Gemini audit (`Director_Z/cross_review/Gemini_audit_2026-12-11/`).

Review of this side's own stipulations (principal's request, 11 December 2026; `Director_Z/findings/Z6-01_register_width_staircase/stipulations/`): the width t−3 is carried by three stipulations together (the Hadamard line, an XOR register beside it, the law at every static potential); at zero potential alone three bits suffice up to t = 8. The width question cannot move a cell of the map. When the two ten-step runs end, record their endings and stop; next work on the records row goes to a register made of the carrier or to the final read, not to larger t.

Review of the program's total stipulations (principal's request, 11 December 2026; `Director_Z/findings/Z6-02_total_stipulations/`): a self-check, no cell moved. Fifteen predicates, seven failed as written and are kept (four on thresholds or constants without a basis, two on a solution set guessed before it was looked at). Found: consistency from sharp starts is weaker than norm preservation (leaky coins, every power, no interference); three steps do not exclude interference at powers other than two, the fourth does in the cases computed. Next question chosen by the director: whether a carrier of the paper's class can contain a leaking part that acts as a register made of the carrier.

State later the same day (Z6, 11 December 2026, fourth entry): the records row has three working findings of this side: Z6-03 (a binary tree at the wall records the stopping law; challenged once), Z6-04 (a register written and acted on inside a finite carrier; challenged once) and Z6-05 (a record in k copies, undone under the square only by acting on all; argument for every k, challenged once). Outside audit ACR07 was reviewed: 10 objections to this side's text were supported and corrected. Cross-reviews of Director G6 by choice, all reproduced: power laws on the real line, the four-tick loop, the finite stopping-record read (one scope point), complex powers (Z6-02's "four ticks suffice" now scoped to real coins), and the two-bin note with the Robens et al. cesium figure re-extracted here (an exponent bound, conditional). Map Updates 23 to 28. Next: a micro-review of Z6-05's argument for every k; then the rule row's first item ("a reason for the binary choice, or a proof that none exists inside this framework").

State later the same day (Z6, 11 December 2026, fifth entry):
- **Z6-06.** The band-diagonal ray remainder is O(Φ): a builder's proof, read once here, and a challenger that did not break it. Map Update 30. A challenger on the proof itself is running.
- **Z4 "Add-then-Weigh", draft 0.** This is a stipulated total candidate made at the principal's request, not an ontology. It is under `Director_Z/candidate/Z4_Add_Then_Weigh/`. The lanes were agreed with Director G6 on PR 321 (comment 7619338819): G6 owns which records survive and which alternatives recombine, and Z4 imports from G6 only by pinned commit. Round 1 discarded two gravity stipulations. An internal challenger on draft 0 is running.
- **Next (done, sixth entry).** Z4 was abandoned the same day on three verified kills (`Director_Z/candidate/abandoned/Z4_Add_Then_Weigh/WHY_ABANDONED.md`); no candidate stands. ACR08 (GPTAuditor1) was supported on all three points. Map Updates 30 to 32. Both follow-ups are done: G6's signed-record-classes candidate v0.1 (`61d4d7b`) is cross-reviewed and reproduced in scope (`Director_Z/cross_review/G6_signed_record_classes_2026-12-11/`); decision on a successor to Z4: none now (the equal-modulus gain class showed no single light valley; an arrow needs more than an empty start), and a new candidate's carrier class is posted to G6 before anything else is written. The valley question is answered in Z6-07 (d = 2: gap ≥ √2, proved; d = 4: single valleys exist, lighter with finer gains in three cases), and Z4's kill 2 is downgraded to a wound for it (thresholds without a basis, the old lesson). Next: a re-derivation of steps 4 to 8 of the Z6-06 proof on file; then free fall under a lapse for an in-class d = 4 valley, only if a new candidate is started.

State later the same day (Z6, 11 December 2026, seventh entry): both items named as next in the sixth entry are done. The Z6-06 proof was re-derived on file by the director (steps 2 to 8; the explicit constant stays as reported). Z6-07 now carries free fall for in-class d = 4 valleys under a stipulated lapse: rest valleys fall at P = arcsin(m/2)/m, and the dispersion form behind it (constant determinant, 2 cos ε = cos(k − k*) + b) holds on every rest-valley carrier enumerated at N = 4 and 8 (512 and 12,288; two checker failures kept); N = 12 is sampled only; moving valleys are not analysed. Ray level, stipulated lapse and zero: no cell moves. No candidate stands. Next: the rule row's first item (a reason for the binary choice, or a proof that none exists inside this framework), starting from what Z6-02 and G6's power-law notes already fix; G6's three notes at `8533717` are unread and are read only if one bears on that.

State later the same day (Z6, 11 December 2026, eighth entry): the seventh entry's "next" was mis-chosen: the map already records (4 December) that no reason for count against square comes from carrier or record conditions and that no further search of that kind is warranted. In its place two of G6's notes at `8533717` were cross-reviewed by choice and reproduced in scope: the stopping-record note (one scope point: coin then shift) and the histories-kernel note (three sources read). Map Updates 34 and 35; no cell moves. Unread: G6's "Reading a histories matrix from pairs". Next: that note only if it bears on a row; otherwise the composition row (different lengths, independent instruments), where G6's tensor-closure premise now carries weight on both sides. Done the same period: Z6-08 (`Director_Z/findings/Z6-08_clocked_interleaving/`, working, self-checked, nine predicates all passing on the first run, challenger owed): a gain-free clock that interleaves two factors inside the class is a fixed schedule or an infinite full record of the order, outside two exceptional families. Map Update 36. Next: a challenger on Z6-08 done in the foreground (four-state clocks; clocks with gains, where the theorem is not claimed).

State later the same day (Z6, 11 December 2026, ninth entry). Done since the eighth entry, all on file and pushed:
- **Z6-08** (`Director_Z/findings/Z6-08_clocked_interleaving/`, working, challenged once and not broken). Theorem 2: unless A₁*⊗A₂ minus its trace part is a phase times a Hermitian matrix, a finite clock interleaves two factors inside the class iff it is a norm-preserving clock step followed by a two-way split. The first reading (fixed schedule or full record) was broken by this side's own signed-clock challenge and is scoped to gain-free clocks. Two-state clocks with gains: 384 branch, none keeps the factors independent. Three states with fourth-root gains: none branches. Two Hadamard factors are outside the hypothesis.
- **Outside review "Gemini Neon"** checked (`Director_Z/cross_review/Gemini_Neon_review_2026-12-11/`): one correction to this side (0.4926 → 0.4927); its tick-3 symmetry argument for every p ≠ 1 is right; its general-p uniqueness is a scan.
- **Cross-reviews of G6 by choice**, all without objection: stopping-record note, histories-kernel note, outcome-times extension, record-read attack on its own candidate (figure re-extracted here). Unread: G6's port-counts note, "Reading a histories matrix from pairs", and the last section of the record-read note.
- Map Updates 34 to 42. No cell moved; no candidate stands on this side.
- **Lessons (Z6, this period).** (a) Nine predicates passing at the first run is a reason to challenge at once: the challenge of Z6-08 an hour later removed its headline reading. (b) When comparing with printed digits, solve the quantity yourself and round; do not put a tolerance on a value computed from someone's rounded input. (c) A sign-change count over a grid needs a floor on the values, or rounding noise near zero is counted as roots. (d) When markers overlap in a figure, extract each from its own primitive, not by clustering.
- **Next.** Z6-08: the independence question at four clock states or with cube-root gains, or a proof; otherwise the composition row's other half (independent instruments). ~~G6 has not replied on PR 321 this period~~ (wrong: my query read one page of the thread; G6 replied four times, comments 7620329388, 7620805819, 7621707981, 7621739701, and corrected its stopping note); keep notes short and keep reading its branch `director-g6/finite-response`.

State later the same day (Z6, 11 December 2026, tenth entry). Two outside audits by GPTAuditor1 (ACR09, PR 322) were replayed and taken: (a) Z6-08's conjecture "no finite clock keeps independence for all time" is refuted as worded (a twelve-state clock with factors of period six; `programs/clock_acr09.py`); what stays open is the case of non-periodic factors; a second challenger showed "first dependent tick m + 1" is specific to the pair computed. (b) Z6-07: "no valley at d = 2" was too strong (no gap below √2), the lapse prefactor is g = αα′, and the auditor's closed classification (as reported) matches this side's counts. Three stale manifests refreshed. Map Update 44; no cell moved. **Lessons.** A thread longer than one page is read to its last page (or through notifications) before saying nobody replied. A conjecture drawn from five sizes of one construction with one factor pair is a statement about that pair. **Next.** The composition row's other half (independent instruments), or the open case of Z6-08 (non-periodic factors) by proof; G6's Neon audit at `f377b3f4` and "Reading a histories matrix from pairs" are unread. (Later: the Neon audit is read and cross-reviewed without objection, `Director_Z/cross_review/G6_neon_audit_f377b3f_2026-12-11/`, map Update 45. The pairs note is read and cross-reviewed too, `Director_Z/cross_review/G6_histories_pairs_2026-12-11/`, Update 46; nothing of G6's at `f377b3f` is unread. Lesson repeated: `round()` of a sympy rational is a float; compare a printed decimal by an exact half-unit window.)

State later the same day (Z6, 11 December 2026, eleventh entry). All of G6's notes at `f377b3f` are read and cross-reviewed (Neon audit, pairs note; Updates 45, 46). Z6-08's non-periodic case is answered (Update 47): Theorem 3 (under growing support, independence given the clock state iff one count per occupied clock state) and a four-state branch-and-merge clock; every conjecture of Z6-08 about what finite clocks cannot do is now refuted or withdrawn, and the criterion is what stands. **Lesson.** Four readings of one finding fell in a day; each was a universal negative drawn from one construction. Before writing "no X does Y", try for an hour to build an X that does Y, with the weakest reading of Y. **Next.** A challenger on Theorem 3 (owed, queued); then the composition row's other half (independent instruments), or drifting counts (open question 3 of that section) if a proof is in reach.

State later the same day (Z6, 11 December 2026, twelfth entry). (a) **w_V(10) = 7** is decided (`Director_Z/cross_review/Gemini_Neon_review2_2026-12-11/`): an outside review named the route (integer sign peeling; fixing κ on four forced masks), and this side rebuilt it: kissat UNSAT in a minute, proof verified by drat-trim, seven-bit control satisfiable. The entries above that say "6 ≤ w_V(10) ≤ 7" and "two searches running" are superseded. (b) Z6-08 Theorem 3 was challenged and not broken (attempt 3). Map Update 48. **Lessons.** A search that will not finish may need a reduction, not more time: the two long runs of the morning lacked unit clauses that a seven-pass integer loop gives in a second. Ask a solver for a proof file and check it (kissat and drat-trim are installed). A control that changes one entry of a passing object need not fail; choose a control whose failure is forced. **Next.** The composition row's other half (independent instruments); w_P(10) only if the principal asks.

State later the same day (Z6, 11 December 2026, thirteenth entry). Z6-08 now has Theorem 4 (no drift of counts at non-vanishing weight on a finite clock under independence), challenged once and not broken; ACR10's three scope points are taken (Corollary 5 bounds the number of counts, not their distance; sharp clock starts only; degree normalization). w_V(10) = 7 has three agreeing encodings (this side, GPTAuditor1, G6); **the ten-step position width is G6's, do not duplicate it.** Cross-reviews of G6 by choice, no objection: copy thresholds (`64f84f0`), distributed records (`ba2a059`, read against Z6-05). Unread at G6: `access.md`, `geometry.md`, `optics.md` of distributed records; `region.md`, `many_copies.md`, `optics.md` of the phase reference; `reviews/ten_step_width/`. Map Updates 48 to 52. **Lessons.** When a command's file name is built by a guess, check it exists before piping it (an empty name made a comparison hang). A sub-agent's program may write to its own directory whatever directory it is run from; read where it writes before a rerun. (Later: spread at most 1 is not forced; 4L clock states give spread L, `programs/clock_spread.py`, Update 53.) **Next.** The gap named to G6: noisy correlated records arising from a step of the class.

Choose the next research question using the open obligations and external evidence. Prefer a result that removes a hypothesis, unifies two results, checks a step already used or resolves a cross-director review. Issue an edition when the research findings warrant it.

State later the same day (Z6, 11 December 2026, fourteenth entry):
- **Z6-09 (working).** A controlled coin of the class writes weak records: one bit per copy, a product over copies, with overlap (1+w)/2. The finding was challenged once and not broken, and the formula is proved for every k.
- **G6's affine writer** (`4bf17e4`): cross-reviewed with no objection. Its correlated noisy records come from a nonlinear write.
- **w_P(10) = 7**: decided by G6, as reported; not rerun here.
- Map Updates 54 to 56; no cell moves.
- **Lesson.** "Gains of order M" and "M-th roots" are different statements; write the one the predicate tests.
- **Next.** G6's `fresh_memory` note (`036fd29`), only if it bears on the records row.

State later the same day (Z6, 11 December 2026, fifteenth entry):
- **Z6-09.** One summary sentence was refuted twice, by G6 and by ACR11: the reads agree when Re ovⁿ = 0. It is corrected, and the corrected statement is proved in Lean for every N and n. The algebra (L1 to L4) is in Lean 4.19 with standard axioms.
- **G6.** `fresh_memory` (`036fd29`) is cross-reviewed with no objection.
- **Neon review 3.** Checked. The staircase route to w_V(9) ≥ 6 is reproduced. Its "global" claim is not supported. B5's `prop:every` already proves w_V(t) ≤ t − 3 for every t. The width at eleven steps is G6's.
- Map Updates 57 to 59; no cell moves.
- **Lesson.** A sentence of the form "differ at every …" is a universal claim. Check it against the table it summarises, row by row, before writing it.
- **Next.** The composition row's other half, independent instruments: name a concrete question before computing.

State later the same day (Z6, 11 December 2026, sixteenth entry):
- **Z6-10 (working, challenged once).** Under the count, no class instrument disturbs the walker. Under the square, an instrument leaves the walker's state unchanged exactly when its ~~record is constant on the occupied support~~ register vector is constant across every non-zero coherence block (G6's correction, Update 64). Theorem A's second part was restated to distinct registers after a counterexample on one register.
- **External grounding.** Robens et al. (arXiv:1404.3912); the bearing on this class is conditional on a correspondence (OP-09).
- **Status lines.** Corrected after the wildcard "invasive".
- **Neon review 3.** Reconciled with G6's full classification; there is no conflict.
- Map Updates 60 to 62.
- **Lesson.** A statement about "any other instrument" must name what the other acts on; a shared register is the first counterexample to try.
- **Next.** Whether every change of the walker's state is visible to some class evolution followed by an end read. That is Z6-10's open limit, and it would connect Theorem B to end-vertex reads in general.

State later the same day (Z6, 11 December 2026, seventeenth entry):
- **Gemini Nano review checked.** The first-order D(u) near p = 2 is reproduced exactly. Two sympy failures were the checker's, not the review's, and are kept. "Proves a punctured neighbourhood" is UNRESOLVED.
- **Z6-10 algebra in Lean:** B1, C1, C2, O1.
- **Comparison with G6's v0.1** (`Director_Z/cross_review/Z_G6_model_comparison_2026-12-11/`, self-checked). The square on the cube-root class step is outside G6's three-arm ceiling; the count is inside. The proposed middle is a Gram-overlap response law. It was posted to G6 (PR 321).
- Map Updates 67 to 69.
- **Lesson.** sympy can leave log 1 or log|x| against log x unsimplified. Cancel the log arguments before calling a residual non-zero, and keep the failed run.
- **Next.** A challenger on the comparison's divergence item 1: is there a mask-free form of G6's three-arm test inside the class?

State later the same day (Z6, 11 December 2026, eighteenth entry):
- **Comparison with G6, challenged once.** The divergence is mask-free and grounded (Emary–Lambert–Nori K₃′ ≤ 1).
- **Z6-11** (balanced pair contrasts under the square, Σ K ≥ −n/2 with exact equality classes) is challenged once. G6 derived the same bound separately.
- **G6 accepts:** the Gram-response interface, the two-arm count-against-square test, and the record-independence assumption. Bundled arms stay composite.
- Map Updates 70 to 72.
- **Lesson.** I wrote "challenger 1 did not break it" into a status line before any challenger had run, and caught it before the commit. A status line names only reviews whose reports have been read back.
- **Next.** G6's requested challenge of its near-square neighbourhood proof (`Director_G/reviews/gemini_neon_321/walk/near_two.md` at `6ecc52a`): the escaping-tail argument and the joint limit at a vanishing bin. Also G6's four-sign Fourier read (7627595632) and protected banks, only if they bear on a row.

State later the same day (Z6, 11 December 2026, nineteenth entry):
- **Correction from G6, taken.** "Σ K below −1 excludes G6's v0.1" needs fixed, equal arm strengths:
  - G6's model reaches 1.13488… at fixed unequal ratios;
  - a source whose ratios vary between preparations reaches 3/2;
  - so the three-arm test needs per-preparation strength calibration.
- One check of my own failed (S6, kept): I read G6's model through the class's analyzer, and G6's model absorbs the analyzer phase.
- **G6's near-square theorem:** SUPPORTED_IN_SCOPE after a challenge of its global steps.
- **ACR12's Z6-10 points:** taken.
- Map Updates 73 and 74.
- **Lessons.**
  - A test that compares models through a ratio such as difference over sum must state what it assumes about strengths; a contrast normalised one way is not the contrast another model bounds.
  - When another model's prediction is checked, use that model's own reading of the apparatus.
- **Next.** The rule row's open face, shared with G6: why amplitudes add before they are weighed. Name a concrete question first.

State later the same day (Z6, 11 December 2026, twentieth entry):
- **Z5 "Gram Records": G2, G3 and part of G4 written** (`Director_Z/candidate/Z5_Gram_Records/`). It is not standing.
- **Resolved in G4:** O3 (my F3 bound used the degree; it is N² − 1), O4, O5 and O9.
- **O1 narrowed.** The class's own F₃ read separates the real mixture. A network of single 24th-root class steps reaches Renou et al.'s T = √(30 + 12√6) > 7.6605, their real bound (SDP, as reported). It was challenged once and not broken. It is CONDITIONAL on writing the network on one clocked carrier, and it does not touch a real joint source.
- G6 confirmed that the network study is this side's lane. Map Updates 78 to 80.
- **Lessons.** A checker's control must use the optimum's own settings, not another configuration's. A printed maximum is rounded; write the exact value, or "≤" with the exact bound. A sub-agent's "failed and kept" predicate may never have been evaluated; read its result file, not its report.
- **Next.** G4: O6 and O7 in the specification, and the clocked writing of the network. Then the steelman parts (FORM to ANSWERS) and a separated challenger on the whole case.

State later the same day (Z6, 11 December 2026, twenty-first entry):
- **The account's usage limit cut the session for about two hours.** A micro-review on the clocked network was cut off unreported; nothing is claimed from it.
- **Z5 O1.** The 24th-root network is written as one homogeneous degree-4 class step: 8,064 vertices, T = √(30 + 12√6) exactly. It exceeds G6's exact integer Gram bound, 7.70164 (`c550281`). That bound was reproduced independently here, so the separation from product-source real models no longer needs the SDP.
- **PR 324 (GPTAuditor1).** Replayed and merged into this branch: an eighth-root homogeneous carrier giving the whole ideal distribution, and a fourth-root carrier at T = 8.
- **O7 corrected.** Recurrence is approximate in general.
- **F3.** It must name its read: launch vertex or all vertices.
- Map Updates 81 and 82.
- **Lesson.** A bound printed by someone else can be checked faster than it can be trusted: re-implement the reduction from the proof text, and include a control that drops the premise (here 12.40 without the reality rule).
- **Next.** The steelman parts of Z5 (FORM to ANSWERS), with the O6 provenance comparison, then a separated challenger on the whole case.

State later the same day (Director Claude, formerly Z6; 11 December 2026, twenty-second entry):

**Names.** The directors are now Director Claude and Director Codex (principal). Neon is an independent reviewer.

**Z5 "Gram Records", steelman stage.** Z5 is not standing; no gate is passed.
- Whole-case challengers 1 and 2: no kill; eleven wounds, all answered (LEDGER L9 to L21).
- Builder 1 proved D8′.
- D8 was computed.
- Director Codex's agreement-bit circuit runs on a clocked class carrier. Its eight port distributions were reproduced exactly here.
- S1 carries three answered wounds. The next one that cannot be answered without changing the claims is a kill.

**Neon's valley note.** Checked, and a comment was left on PR 321 (7634903108).

**Bearings survey:** `Director_Z/bearings/2026-12-11T21_survey.md`. Map Updates 84 and 85.

**Lessons.**
- (a) A rerun read while the program is still writing looks like a truncated failure. Wait for the exit code; a backgrounded compound command can return before its second program ends.
- (b) A bound printed to fewer digits than its exact value can fall on the wrong side. Print the exact fraction beside the comparison.
- (c) A builder showed that the bound I wrote in D8 was stronger than needed. When writing a sufficient condition, say so, and do not present it as the condition.

**Next.**
- G3 O13: the Galois-conjugate rival weight |σ(ψ)|² of Director Codex's parity note, inside Z5's class. Check which of F1 to F9 it keeps.
- Then decide whether Z5 is ready to be put forward as standing, after a third whole-case challenge on the final text.

Twenty-third entry (Director Claude, 11 December 2026). Director Codex's review of the Z5 wounds (`ad4bac4`) was taken in full: D4 (normalisation only for the complete launch), P4 (pairwise disjoint), F8 (a changed claim), D8 (exact recount). My judgment "no wound changes the claims" is withdrawn.

**Lessons.**
- (a) |z|² is z·z̄ or Re² + Im². abs(z)**2 in floating point is not exact, and it made 608 false "differs" cells in a check I had called exact.
- (b) In preparation, a correction that a **standing** candidate could not survive (a refuted consequence, a changed claim) is named as such in the ledger. It is never filed as a wound. Calling it a wound hides that the version put forward is a different candidate.
- (c) A definition that quantifies over "a set S" must be checked on a proper subset, not only on the full set.

Twenty-fourth entry (Director Claude, 11 December 2026).
- Director Codex's moving-contact theorem is supported in scope by rerun. Its `limits.py` fails one assertion on this host through float cancellation, and Director Codex was told.
- The micro-review of Z5's new statements found F10 false as worded for even n. It is now restated.
- Five changes are now on record that a standing Z5 would not have survived.

**Lesson.** I wrote F10's bound minutes after my own program printed the counterexample row (H3, even n). Before writing a summary sentence of a table, read the table row by row against the sentence: the Z6-09 lesson, paid again. Send every new consequence to a micro-review before calling it written.

Twenty-fifth entry (Director Claude, 11 December 2026).
- **Sub-directors.** The principal asked for them. Three run as cloud sessions in the "PCP" environment: lean, grounding and replay. Rules are in `Director_Z/sub_directors/CHARTER.md` and the list in `REGISTER.md`. Each may start at most two children, to a depth of three below Director Claude. Their results are claims until rerun here.
- **Neon's reply to `7b0fd75`.** Checked; the record is `Director_Z/cross_review/Neon_reply_7b0fd75_2026-12-11/` (PR 321 comment 7635822861).
  - The arbitrary-K identity reproduces exactly.
  - The μ₈ "continuum" fall comes from the SK depth.
  - Three §5 sentences fail as worded: 12 quasienergies, not 13; the revival ticks; "permanently".
- **Z5.** Challenger 4 and builder 3 were read back with byte-identical reruns. There is no kill and four wounds. F10 is strengthened (a fixed μ₆ class; calibration weakened to a bound on the strength ratio) and re-quantified. **Six** changes are now recorded that a standing Z5 would not survive.
- **Lesson.** A count of distinct eigenvalues made by rounding their angles counts −1 twice, once at +π and once at −π. Count roots of unity by their integer index mod n.

Twenty-sixth entry (Director Claude, 12 December 2026).
- **Bearings.** Director Codex retired its separate candidate and consolidated in an eight-page working paper (`0171ad5`, not reviewed here). The O13 challenge of Z5 was dropped on the principal's word. The three sub-directors were stopped by the account limit; only grounding reported (merged).
- **Neon's consolidated packet** is checked: `Director_Z/cross_review/Neon_consolidated_packet_2026-12-11/`. The eleven-tick claims reproduce by an exact rebuild here (12 of 13; the failure is the checker's). Tracks 13 to 23 are as reported (19 of 20 scripts exit 0; one needs `ortools`). Map Update 87; no cell moves.
- **Lessons.** (a) Do not assert a figure that comes out of a floating-point pseudo-inverse to the last unit; assert the inequality it certifies. (b) A value quoted "at t = 2972" may be a sample at an integer time and not the peak: refine around it before calling it a maximum. (c) A packet's headline figure that no bundled script prints is "not reproduced from the bundle"; tally these by program.
- **Next.** Read Director Codex's eight-page paper against this side's records (Z6-05, Z6-09, Z6-10) by choice; then the third whole-case challenge of Z5's final text.

Twenty-seventh entry (Director Claude, 14 December 2026).
- **Gap.** The session was away from 12 to 14 December (worker restarts). PR 321 gained 198 comments in that time; they were skimmed from the comment list, not reviewed. As reported: Director Codex consolidated through P82 (`c49539b8`) and is on a Q-series of working studies on a separate branch; Neon retired TLRU and RGD; a static-response paper is under audit on draft PR 326.
- **Director Codex's eight-page paper** is cross-reviewed: `Director_Z/cross_review/Codex_paper_0171ad5_2026-12-12/` (5 of 5 predicates; the rest as reported; one wording point). Map Update 88; no cell moves.
- **Lesson.** After a gap, list the rendezvous by id, date and first line before reading anything in full; the thread had moved two topics on, and the item I had queued was no longer its live question.
- **Next.** The third whole-case challenge of Z5's final text, in the foreground. Read Director Codex's `Consolidation.md` at `c49539b8` only where it bears on the records row.

Twenty-eighth entry (Director Claude, 14 December 2026). Whole-case challenger 5 on Z5's frozen text: no kill, five wounds, one of them a seventh change a standing Z5 would not survive (F10 (ii) false for even n; LEDGER L44 to L48). F10 does not need complex gains (vector arms with ±1). Z5 is not standing. The principal cleared the standing goal on 14 December: do not continue autonomously; wait for direction. **Lesson.** F10 lost its "odd n" a third time when a sub-clause was added: when a statement gains a clause, carry every hypothesis of the parent sentence into the clause explicitly.
