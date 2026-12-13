# Adversarial Claim Review Record: Reversible Gem-Dynamics Universe (RGD, $\mathcal{R}_{\ge 8}$)

**Profile:** FOCUSED (ACR 1.0: `acr.core`, `acr.mathematics`, `acr.science`; adopted via principal-authorized research mandate relayed by Director Codex).<br>
**Subject Status:** **Stipulated, non-field, background-independent toy universe** — explicitly **not** a total ontology and **not** a claim about our physical world.<br>
**Prior Candidate Status:** TLRU (`54R`) remains retired as a total-ontology candidate; all prior files under `toy_universe/` and elsewhere remain untouched.

---

## 1. Review Question & Motivation After TLRU

After retiring TLRU (`54R`) because its fixed lattice failed topological closure (disconnected components, tori/Klein bottles, Möbius bands) and its permanent `11`-walls forced immutable ROMs and P63 infinite-line measure camouflage, we asked:

> **If we discard fields, spatial lattices, background coordinates, and static walls completely—making space itself a finite unlabeled 3-edge-colored cubic graph (2D combinatorial surface / gem) evolving via strictly radius-3 local reversible combinatorial Dehn twists ($\mathcal{R}_{\ge 8}$)—what genuinely improves on exact mathematical tests, and what new obstructions survive or replace permanent walls?**

---

## 2. Actual Givens, Stipulations, and Failures of Totality

- **Primitives (see [specification.md](specification.md)):** Finite vertex set $V$ ($|V| = 2N$), three fixed-point-free involutions $(\tau_0, \tau_1, \tau_2)$, unlabeled equivalence modulo $S_{2N}$, and cyclic radius-3 local twist law $\mathcal{R}_{\ge 8} = R_{2,0\to 1} \circ R_{1,2\to 0} \circ R_{0,1\to 2}$ twisting $\tau_c \mapsto \rho_{a,b}\tau_c\rho_{a,b}^{-1}$ ($\rho_{a,b} = \tau_a\tau_b$) iff $(a,b)$-cycle length $L \ge 8$.
- **Rivals tested:** $\mathcal{R}_{=8}$ (strictly-octagon twist) and $\mathcal{R}_{=6}$ (hexagon twist).
- **Explicit totality gaps (stipulated, NOT derived):** Finite size $2N$; restriction to the dynamically invariant connected orientable sector $\mathcal{G}^{\mathrm{conn,bip}}_{2N}$; cyclic color ordering and active threshold $L \ge 8$; external sampling measure.

---

## 3. Summary of Dispositions

| Claim ID | Commissioned Claim (Scoped) | Disposition | Key Checked Evidence |
| :--- | :--- | :--- | :--- |
| **RGD-C1** | $\mathcal{R}_{\ge 8}$ is a radius-3 local, label-equivariant bijection with exact time-reversal $\Theta = R_{2,0\to 1}\circ\Pi_{(02)}$, conserving connected components and bipartiteness (2D orientability) while dynamically changing Euler genus inside a finite causal cone. | **`SUPPORTED_IN_SCOPE`** | Theorems RGD-1 & RGD-2; exhaustive check on all `13,824` bipartite $2N=8$ gems (`10,224` connected, `3,600` disconnected): `0` symmetry/reversibility/connectedness/bipartiteness violations, `864` $\chi$-changing orbits (`max_chi_span=2`); ballistic cone on $5\times 5$ hex torus (`max_vac_radius: 6 -> 12 -> 17 -> 19 -> 20`). |
| **RGD-C2** | $\mathcal{R}_{\ge 8}$ admits **no** permanent finite causal firewall (every finite bipartite open gadget $W$ with $\ge 1$ dangling half-edge is breached in Substep 1 and Full Step 1 by an explicit finite connected bipartite exterior $E$). | **`SUPPORTED_IN_SCOPE`** | Exact universal proof (Theorem RGD-4, all boundary-color cases: color 2, color 0, and color-1-only); `5/5` canonical gadgets breached in 1 step; adversarial `2N=12` isolated partial-frozen witness (`period=2`, `4` frozen verts `{0,2,10,11}`) immediately shattered in Substep 1 & Full Step 1 upon coupling to an active 8-cycle. |
| **RGD-C3a** | Eliminating permanent causal walls yields single-sector global mixing on active connected orientable gems $\mathcal{G}^{\mathrm{conn,bip}}_{2N}$. | **`REFUTED_IN_SCOPE`** | Exact Theorem RGD-3 ($\mathrm{sgn}(M_c)$ conservation at every substep): splits $\mathcal{G}^{\mathrm{conn,bip}}_{2N}$ into **4** dynamically disconnected $\mathbb{Z}_2^2$ face-parity sectors $(F_{01}\bmod 2, F_{12}\bmod 2, F_{20}\bmod 2)$. Verified on all `10,224` connected $2N=8$ gems: sizes `2448, 2592, 2592, 2592`, `0` cross-sector transitions. |
| **RGD-C3b** | A single local 2-edge swap defect on the $5\times 5$ flat hexagonal torus (`450` verts, $\chi=0$) can persist as a localized stationary or propagating excitation under $\mathcal{R}_{\ge 8}$. | **`REFUTED_IN_SCOPE`** | Exhaustive scan of all `108` local 2-edge swaps within graph distance `6` (`12` preserving $\chi=0$, `96` with $\chi=-2$): **`108/108` fully detonate** (`450/450` verts altered by $t=5$, $\chi(t=10) \in [-212, -190]$, genus $g \in [96, 107]$). Contrast: Rival $\mathcal{R}_{=8}$ freezes **`108/108`** swaps (`period=1`); Rival $\mathcal{R}_{=6}$ destroys the flat vacuum itself in 1 step ($\chi: 0 \to -60$). |
| **RGD-C4** | In the wall-free $\mathcal{R}_{\ge 8}$ bulk, an infinite-duration ($t \in \mathbb{Z}$) tracked radius-$r$ local spacetime film around a vertex in an actively evolving, genus-oscillating connected orientable universe identifies its global topology (size $2N$, odd-step genus, and $\mathbb{Z}_2^2$ parity sector). | **`NOT_IDENTIFIED_IN_SCOPE`** | Theorem RGD-5 + exact period-`16` $\mathbb{Z}$-voltage covering tower $G_{16}^{(m)}$ (`0` holonomy violations across `48` substeps, `max_raw_vol=3`): $G_{16}^{(9)}$ (`144` verts, $\chi \in \{0,-18\}$, genus $1\leftrightarrow 10$, parity `(0,1,1)`) and $G_{16}^{(10)}$ (`160` verts, $\chi \in \{0,-20\}$, genus $1\leftrightarrow 11$, parity `(0,0,0)`) have `0` projection commutation violations and **100% identical joint time-tracked spacetime films** at radii $r=1,2,3,4$ (and identical anonymous rooted balls at $r=1..5$) across all `48` substeps (all $t \in \mathbb{Z}$). |

---

## 4. What Changed on Mathematical Tests (Honest Pivot Points)

1. **Gauge triviality killed naive 2-cycle/4-cycle twists:** Checking commutation before coding revealed that any conjugation $\sigma$ commuting globally with $(\tau_a, \tau_b)$ (including all 2-cycles and 4-cycles!) is a pure vertex relabeling—forcing $L \ge 6$ for genuine topology evolution, and $L \ge 8$ to keep flat hexagonal tori ($\chi=0$) as an exact vacuum via Gauss–Bonnet $\chi = \sum (1 - k/3) f_{2k}$.
2. **Adversarial search nearly broke wall-freedom—and sharpened Theorem RGD-4:** Random sampling at $2N=12$ uncovered an active connected orbit (`period=2`) with `4` permanently frozen vertices (`{0,2,10,11}`, two `(0,1)`-digons). Inspecting it revealed that its freezing depended on the exterior lacking any active `(0,1)`-cycle; coupling vertex `0` to an active `(0,1)`-8-cycle shattered it in Substep 1, guiding the airtight universal proof of Theorem RGD-4 (including the non-obvious Case 2b for color-1-only boundaries).
3. **Eliminating permanent walls did NOT solve storage OR local-film non-identifiability—it replaced them with two sharper dual obstructions:**
   - **Vacuum metastability / explosive hyperbolic thermalization (RGD-C3b):** Without walls, every single local 2-edge swap on the flat hexagonal vacuum detonates the entire surface into maximal-genus hyperbolic foam within 5 steps (`108/108`), whereas narrowing the predicate to $\mathcal{R}_{=8}$ freezes `108/108` swaps (because merging two 6-cycles yields a 12-cycle, never an 8-cycle).
   - **Wall-free covering-tower camouflage (RGD-C4):** Even with zero permanent walls, exact periodic $\mathbb{Z}$-voltage covering lifts ($G_{16}^{(m)}$) produce arbitrarily large finite-radius **infinite-duration** tracked spacetime-film counterfeits with different sizes, different oscillating genera, and opposite $\mathbb{Z}_2^2$ topological parity sectors.
4. **First-try covering check caught a static trap:** Our earliest $2N=8$ $\mathbb{Z}$-voltage tower (`period=2`) turned out to have `unlabeled_distinct = 1` (pure relabeling!). Explicit unlabeled-distinctness and Euler-oscillation filtering led to the genuinely topology-changing $G_{16}$ tower ($\chi \in \{0, -2m\}$).

---

## 5. Independent Verification, Integrity & Access Record

- **Access Settings (ACR Core 15.8):** `delivery=TOOL_ASSISTED`, `grounding=SUPPLIED_ONLY`, `execution=EXECUTED`, `observability=BLACK_BOX`, `reasoning_trace=UNKNOWN`.
- **ACR Fidelity Check:** Validated [fidelity_record.json](fidelity_record.json) via `python method/TOOLS/acr.py fidelity` $\to$ `CONSISTENT_AS_DECLARED` (checked below).
- **Host Python Reference ([rgd_verify.py](rgd_verify.py)):** Zero PRNG, zero external dependencies; wrote [checks_output.json](checks_output.json) (`sha256=59c1d3c90652d09bc44ec4931d2420e5cd2ab465971021ffb99f62e930efa7f3`).
- **Independent Bare-Metal PCP-OS Guest ([rgd_guest.c](rgd_guest.c), [run_rgd_guest.py](run_rgd_guest.py)):**
  - Executed under `-IBO`, `-nic none`, `snapshot=on`, zero Python `assert`.
  - **`52/52` exact integer metrics matched** Python reference (`0` mismatches); **`7/7` fail-closed negative-control rejections passed**.
  - Receipts saved in [guest_run/verification.json](guest_run/verification.json) and [guest_run/serial.log](guest_run/serial.log):
    - `guest_uuid`: `7f3624db-8a58-43c2-9d46-92e9a954fa5e`
    - `elf_sha256`: `078daf09cbf0609e849c0c9e85687f4bbc6de2b7ba1848ee0d9efc135e7dd121`
    - `kernel_sha256`: `52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550`
    - `serial_log_sha256`: `bee5fb649190b45eaf2f8d68a4417139b3ce932fe75b1b1daca0fa79f2877241`
    - `termination`: `CONFIRMED (exit_code=1)`; `0` live `qemu-system-x86_64` processes verified post-run.

---

## 6. Technique Account & Assessment

- **What helped most:**
  1. Checking algebraic commutation and permutation-sign invariants *before* large searches (immediately yielding gauge-triviality of $L\le 4$, exact time-reversibility $\Theta$, and the $\mathbb{Z}_2^2$ parity obstruction).
  2. Searching directly for counterexamples to our own wall-freedom conjecture (`G_adv` at $2N=12$), then testing whether the apparent wall survived exterior coupling.
  3. Lifting finite cocycles into an exact finite-memory $\mathbb{Z}$-voltage simulator (`substep_Z`) so infinite-duration covering equivalence could be discovered and proved cleanly, then verified directly on concrete finite quotients ($G_{16}^{(9)}$ vs $G_{16}^{(10)}$) under joint time-tracked vertex bijection.
  4. Eliminating all PRNG calls from the final verification script so Python and freestanding C check identical literal witnesses.
- **Closure Assessment:** RGD ($\mathcal{R}_{\ge 8}$) is a clean, wall-free, background-independent diagnostic toy model that genuinely solves TLRU's topological-closure and permanent-wall defects—yet fails strict totality, fragments into 4 parity sectors, detonates single-swap flat-vacuum defects into hyperbolic foam, and still permits exact infinite-duration local-film camouflage via covering lifts. **Reasoned stop:** do not advance $\mathcal{R}_{\ge 8}$ as a total ontology; any future candidate seeking both wall-free local memory and past-bit certification will need an energy/curvature-conserving local rewrite (avoiding runaway hyperbolic detonation) and an explicit observation/boundary contract that breaks covering-deck degeneracy.
