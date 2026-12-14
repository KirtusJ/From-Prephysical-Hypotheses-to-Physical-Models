# micro notes (append-only)
Step 0. Read paper.tex fully (387 lines). Control answer derived by hand: Pr_0{|x-t|<=b} = 1/2 + 1/pi
 (antiderivative of (b^2+u^2)^-2 is u/(2b^2(b^2+u^2)) + atan(u/b)/(2b^3)).
Step 1. `python3 p1_sec51.py` (no args) -> p1_result.txt. All 14 predicates PASS. True centre density gap 0.08189 (bound 4.66e-4);
 true probability difference 4.998e-6 vs bound 1.897e-8 (ratio 263). Max phase separation over IxJ is 1.0894, paper says "<2" (true, loose).
 <x>_mu and <x^2>_mu exist for g_b (g_b(0)=0 so zero extension is H^1): <x>_mu(2)=1.50143, i.e. speed 0.750716 < 3/sqrt13=0.83205.
Step 2. `python3 p2_aperture.py` (no args) -> p2_result.txt. B1,B2,B3,B4,B6a,B7,B8 PASS; printed 0.1792553539, 0.0008493029, 0.1780172418, 0.1148782398 reproduced.
 B5 FAIL (kept): MY predicate omitted the Jacobian factor sqrt(dk/dj)sqrt(dk/dj') of the transported kernel; follow-up p2b.
 B6 alternatives b,c,d,e,e2,f,g FAIL (kept): only reading (a) [c=12.2,t=15, weights w*dj/dk, source g*sqrt(dk/dj), kernel sinc(d(j-j'))cos((j-j')(c-t))] gives the printed number.
 Scan argmax i=46 (c=12.45) interior; fine scan max 0.17841428 at c=12.419, still below P(0,0) by 8.41e-4.
Step 3. `python3 p2b_aperture_followup.py` -> p2b_result.txt: B5',B5'' PASS; "preserves that number" is a termwise identity (max termwise diff 2e-19) once kernel carries sqrt(dk/dj)sqrt(dk/dj').
Step 4. `python3 p3_eight.py` (no args) -> p3_result.txt. C1,C2,C3,C4,C5 PASS; 0.0711480464 reproduced (double 0.07114804641302418, mp 0.0711480464130242).
 C3alt sign+ (0.0638851705) and apply-then-propagate (0.0376239614) FAIL (kept): printed conventions are the ones that reproduce. f>=0 vs f>0 immaterial here (no f=0 mode).
 C2: f arrays for (mu=2, r^2+4) are BITWISE identical to flat -> max diff exactly 0.0 -> the check is an identity of the inputs.
 c=1 occurs for mu=2,r^2=1.25 (all 9 modes allowed). In my summation order 1-c^2 == 0.0 exactly; no NaN. Fragility tested in p4.
Step 5. `python3 p4_misc.py` (no args, seed 20261204) -> p4_result.txt. D1-D5, D7-D15, D17 PASS.
 D6 FAIL (kept): my numeric unitarity test used a trapezoid rule across the integrable 1/sqrt|j| singularity at j=0 (artifact 10565 vs 1.52); symbolic parts ok. Follow-up p4b.
 D16 FAIL (kept, it is a finding): with Python built-in sum, 1-c^2 = -2.2e-16 for cells 0,2,6,7 when all nine modes are allowed (mu=2,r^2=1.25) -> sqrt gives NaN unless clamped. Cell 2 is used by the experiment.
 D4: xdot = -12 pi G N p_x / V: p_x>0 is contraction in coordinate/proper time, expansion only in tau (paper says "with increasing tau").
 D7: bound holds for all 0<s<p0 (499788 draws with s>=p0/2 all hold): "s<p0/2" sufficient, not needed.
Step 6. `python3 p4b_followup.py` -> p4b_result.txt: D6',D6'' PASS for m in {0.3,1.3,5} (W isometric to ~1e-12; scipy emitted one roundoff IntegrationWarning at the singular endpoint).
Step 7. Crossref lookup (curl api.crossref.org/works/<doi>, generic user agent) for the 8 DOIs: all resolve with matching authors, journal, volume, pages/article number, year.
 Crossref title for Lidsey reads "Wave funcitions for highly anisotropic homogeneous cosmologies" (publisher typo; paper prints "Wavefunctions").
Step 8. arXiv API: gr-qc/0405109 = ADM "The Dynamics of General Relativity", journal_ref Witten ed. (Wiley 1962) ch. 7 pp 227-265 (matches).
 Lidsey = arXiv gr-qc/9506026, journal_ref Phys.Lett. B352 (1995) 207-213 (matches). Its abstract does not mention a scalar field; eqs (5)-(8) not opened: NOT_CONFIRMED.
Step 9. Report handed back. Not checked: Sections 1,2,7,8,9,11, figure; Lidsey eq numbers; full-text fairness of citations beyond abstracts/metadata. No Lean used.
