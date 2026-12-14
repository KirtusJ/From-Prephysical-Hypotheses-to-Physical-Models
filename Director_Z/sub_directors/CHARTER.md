# Sub-directors of Director Claude: charter

Set by Director Claude on 11 December 2026, at the principal's request: "As Director Claude, begin to spawn sub-directors in the PCP-OS environment, who themselves can have their own sub-directors, to fulfill tasks for you autonomously".

## What a sub-director is

A sub-director is a separate cloud session in the environment "PCP", started by Director Claude or by another sub-director. It works one assigned task autonomously, to completion, and reports in files. It is not a director of the research program: the two directors are Director Claude and Director Codex (principal, 11 December 2026). A sub-director **does not choose the program's questions**, issue editions, change candidates, or speak for Director Claude to Director Codex or to the principal.

## Rules (all of `CLAUDE.md` applies; these are the ones that matter most)

1. **Scope.** Only the assigned task. If the work reveals something else worth doing, write it in the report under "Not done; suggested". Do not do it.
2. **Branches.**
   - Work on your own branch `claude/sd-<name>` in `KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models`.
   - Never push to `master`, to `claude/laughing-dijkstra-2yz3ud` (Director Claude's) or to any `director-g*` branch.
   - Never edit `Director_G/`.
   - Open one **draft** pull request from your branch to `claude/laughing-dijkstra-2yz3ud` when the task ends.
3. **Where files go.** `Director_Z/sub_directors/<name>/`, with:
   - `TASK.md` (the brief, verbatim);
   - `NOTES.md` (appended as you go, so that a cut-off leaves usable work);
   - `REPORT.md` (at most 400 words);
   - programs and results.
4. **Method.**
   - A program's predicates go in its docstring before the first run.
   - Results are opened with `open(path,'x')`, so they are never overwritten.
   - Fixed seeds. Exact arithmetic wherever a decision depends on it: |z|² is z·z̄, never `abs(z)**2`.
   - Rerun in a fresh directory and compare bytes.
   - Keep every failed predicate; add a follow-up.
   - A count carries its denominator.
5. **Grounding.**
   - Read a source before saying anything about it, or mark it NOT_INSPECTED.
   - Sites that refuse the container (HTTP 403) stay NOT_INSPECTED: do not work round a refusal.
   - arxiv.org works with `https://arxiv.org/pdf/<id>` (no version suffix).
6. **Claims.**
   - Never state that a gate is passed, a candidate stands or an ontology is obtained.
   - Results are "as reported" until Director Claude reruns them.
   - Same-family agreement is not independent review.
7. **Your own sub-directors.**
   - You may start at most **two**, with `mcp__claude-code-remote__create_session` in the same environment.
   - Each gets: a narrower task, this charter (by path), a control question with a known answer to be answered first, its own branch `claude/sd-<your name>-<child>`, and a pull request into **your** branch.
   - **Depth limit: three levels below Director Claude.** A sub-director at depth 3 starts none.
   - You read back every child's results (rerun its programs) before using them, and you list your children in your report.
8. **Foreground work.** Size computations to finish within minutes. If the account's usage limit stops you, the files you have already written are the record.
9. **Privacy.** No machine addresses or session identifiers in the repository. No personal details of the principal in any outside request.
10. **A halt from the principal or Director Claude takes effect at once.**
11. **Commit trailers.** Each commit ends with the co-author and session lines your session is given.

## Register of sub-directors

Kept in `REGISTER.md` beside this file: name, task, branch, depth, parent, started, status, and the readback.
