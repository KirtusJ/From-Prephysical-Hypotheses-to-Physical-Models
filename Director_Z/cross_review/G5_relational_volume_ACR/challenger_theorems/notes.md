# Challenger notes (appended per step)
- Step 0: read paper.tex fully (387 lines). Control: mu=2,k=1,|s|^2=4.36 -> f=16/25, omega=4/5, k/omega=5/4, mu^2/(omega^2+mu^2)=25/29.
- Hand check so far: Thm1 fiberwise identity f_mu(k,r')=f_0(k,r); P=1{|s|>=|mu|} is a multiplier in s so commutes with Pi_mu, U_mu, M_B; sqrt step valid on reducing subspace.
- Step 1: c0_control_algebra.py run (python3 c0_control_algebra.py) -> c0_result.json. A1-A11 all pass. Note: sup|grad G| = 0.6494 (=3sqrt3/8), so '1-Lipschitz' true but loose. Appendix aperture numbers reproduced.
- Step 2: thm1_cartesian.py first run (python3 thm1_cartesian.py) KILLED by OOM at h=0.025 (exit 137) before writing thm1_result.json. Stdout rows kept here:
  h=0.4: norm_disc(mu=2)=0.3027 maxdisc_J=0.08305 unchanged=0.1402 ; h=0.2: 0.05369 / 0.02027 / 0.1383 ; h=0.1: 0.004320 / 0.001723 / 0.1355 ; h=0.05: 0.005964 / 0.002044 / 0.1369.
  mu=-2 rows bit-identical to mu=+2 (T1c pass). Effects non-projectors: inner eigenvalues in [3.7e-4, 0.9988] (T1f pass).
  FAILED PREDICATE KEPT: T1a/T1b "decreases as h is halved" fails strictly at h=0.1->0.05 (0.0017->0.0020). Flat quadrature's own h-to-h change is 0.009 in norm (2.0701->2.0612), so the J discrepancy is inside the grid's own error; integrand is discontinuous on circles |s|=|k_j|.
  Rerun as v2 with smaller batches and args.
- Step 3: thm1_cartesian_v2.py exit 0 (python3 thm1_cartesian_v2.py 0.4,0.2,0.1,0.05,0.025 thm1_result_v2.json; peak RSS ~10 GB at h=0.025).
  maxdisc_J(mu=2) by h: 8.3e-2, 2.0e-2, 1.7e-3, 2.0e-3, 4.7e-4 ; mu=0.7: 2.6e-2, 6.1e-3, 7.7e-3, 5.5e-4, 1.5e-4. Control (unchanged radii) stays 0.137 / 0.037.
  T1a/T1b strict-monotone predicate FAILS at one step for each mu (kept); overall decay by factor ~180 over h 0.4->0.025; flat quadrature's own change h=0.05->0.025 is ~4e-4 per history, same size as the residual. No separation found.
  T1c pass (bit-identical for +-mu). T1f pass (effect eigenvalues inside (0,1): 3.7e-4..0.9988, so sqrt step is exercised with non-projectors).
  T1e: allowed-set mismatches only at r placed exactly on |k_j| (measure-zero boundary, floating rounding): 6/20033 (mu=+-2), 2/20033 (mu=0.7); sqrtE diff 0.0 on the rest; omega abs diff <=9.5e-9 (cancellation next to boundary).
- Step 4: thm3_sim.py exit 0 (python3 thm3_sim.py thm3_result.jsonl).
  E_W(F flat) t=5..80: 0.1687,0.1044,0.0606,0.0333,0.0176 (-> 0, about 1/t). E_W(JF) : 0.5257,0.4893,0.4941,0.5027,0.5079 vs limit 0.51365 (T3b strict-monotone FAILS at t=5->10; kept; JF grid mass deficit 3.1%..0.57%).
  E_G(F): 0.5372,0.5111,0.5029,0.50074,0.50019 ; E_G(JF) 0.6906,0.6612,0.6548,0.6550,0.6565 vs 0.65942.
  T3d: P_F vs P_JF {|x|<3t/4} differ by <= 3.5% relative, equal to JF mass deficit (tails in rho outside the grid).
  T3e/T3f: F: A_T=1.15969 vs <vx^2>=1.15986; Qdiff 0.99983 vs 1. Wst: 0.20953 vs 0.20925; 0.16747 vs 0.16721. 
  FAILED PREDICATE KEPT: JF: Qdiff=-0.705 vs ideal -0.1275 and A_T 1.1369 vs 1.1599. Cause found by hand: J psi has a jump across the circle |s'|=|mu| (interior of the weighted cone) whenever psi(k,s=0)!=0, so <|y|^2> = ||grad_s J psi||^2 = infinity; the finite-time version's moment hypothesis excludes generic Theorem-1 images. Follow-up program jf_tail.py.
  T3g pass: C/T^4 = 1.664 >= 1. T3h pass: R/T=3.43, clipped A_F=1.15967 > clipped A_W=0.20931, errors 3e-5, 2e-4 <= bound 0.283.
  T3i FAILS as designed (JF moments not finite; C' is a grid artefact) - kept.
- Step 5: jf_tail.py exit 0 (python3 jf_tail.py jf_tail_result.json). Truncated E[rho^2; rho<Y] at t=0: F saturates at 2.7382 (Y=80..640); JF = 73.7, 144.5, 284.0, 562.6, 1120.3 for Y=40,80,160,320,640 (doubles with Y: linear divergence). Confirms infinite shape second moment of the Theorem-1 image.
- Step 6: thm2_sim.py exit 0 (python3 thm2_sim.py thm2_result.jsonl). Hypothesis checks: A mass with |v_0|<1 = 0; B sup|v| = 0.4987; C mass |v|>10 = 8.9e-4.
  B (weighted inner disk) 1-P at t=10,20,40,80,160: 1.02e-2, 1.48e-3, 1.15e-4, 3.67e-6, 3.56e-8. T2b pass.
  A (flat, both k signs, amplitude nonzero at cone boundary) P: 2.56e-3, 7.37e-5, 6.98e-6, 8.26e-7, (t=160 see file). T2a pass.
  C: P = 0.71820,0.72687,0.72965,0.73038,0.73057 vs L_C(400-node rule)=0.73759: T2c FAILED TO MATCH (kept). Cause: 32-node radial rule across the kink at r=|mu| (nr64 gives 0.73612 at t=40).
  T2d FAILS for C (refined-base = 6.7e-6 > 1e-6), passes for A (4e-10) and B (2.7e-8). Kept.
- Step 7: thm2_followup.py exit 0 (python3 thm2_followup.py thm2_followup_result.jsonl). Same radial nodes for P and L: nr=32: diff -9.8e-4 (t=40), -6.2e-5 (160), -1.5e-5 (320); nr=64: -1.05e-3, -6.6e-5; nr=128: -1.01e-3, -6.4e-5. Convergence ~t^-2. L_C = 0.7372 +- 5e-4 (rule dependence).
