# When can the two acquisition models produce the same record law?

The finite counts come from section “A control that copies every admitted well” in the local Two_scales_on_one_flight.md. Use the ordered bins (late minus, late plus, other), in units of 1/16384. Each ideal distribution assigns 1472 units to the three bins combined. Preparation failures and early misses already match, and retain their original labels. A detected event keeps its bin, while a lost event gets its own erasure symbol. Every attempted launch is counted.

## Detection can only suppress an outcome

Write x_i for the common recorded mass in bin i. When the two explanations may fit different efficiencies in [e,1], a common record law exists precisely when

    e max(P_i,Q_i) ≤ x_i ≤ min(P_i,Q_i)  for every i.

Necessity follows by intersection of the two efficiency intervals. Sufficiency follows by choosing the fitted efficiencies x_i/P_i and x_i/Q_i; the erasure count agrees automatically since both original totals are 1472. The maximal e is min(47/52,35/39,450/479) = 35/39. At that floor choose x=(94,420,900), giving erasure 58 under each explanation. The plus bin alone separates the population laws above this floor. In this result “monotone loss” means no false additions, cross-bin relabeling, or recovery after erasure. It imposes no ordering on efficiencies across bins.

## Efficiencies ordered by bin

Such ordering is an additional premise. “Other” pools many late positions and has no intrinsic ordinal relation to either tube. If one does impose the displayed bin order and require nondecreasing efficiencies for both explanations, let s_i and t_i denote the two fitted efficiency vectors, with t_i=r_i s_i and

    r=(52/47,39/35,450/479).

Since t_3≥t_2, we have r_3≥r_3 s_3≥r_2 s_2≥r_2 e. The maximal floor is therefore at most h=r_3/r_2=5250/6227. It is attained by s=(h,h,1), t=(r_1 h,r_3,r_3). With both vectors nonincreasing, s_2≥s_3 and t_3≥e give 1≥t_2≥r_2 s_3≥r_2 e/r_3. The same bound is attained by t=(1,1,h), s=(1/r_1,1/r_2,1/r_2). All entries of the exhibited vectors belong to [h,1]. Both constructions continue to work for lower floors. These ordered results use a common direction; changing the bin order or allowing opposite directions gives a different feasibility condition.

## A common nuisance parameter

If the physical nuisance must have the *same numerical value* η_i in the two simultaneous arms, equality requires (P_i−Q_i)η_i=0 for all bins. Every difference is nonzero. Equality is possible only at e=0, by erasing every late outcome. For positive floors, even the plus difference is at least 48e/16384. With separate datasets or independent counterfactual fits, merely specifying the same allowable class of detectors does not enforce a common numerical vector across candidate explanations. A calibration record, or a paired acquisition design enforcing the same efficiencies, determines which identifiability question applies.

A scalar efficiency shared across bins within each fitted model also precludes coincidence at any positive floor because P and Q are not proportional. The results concern equality of full population laws. A possible shared finite transcript, including one entirely composed of early failures, is a different condition and persists above these thresholds. Sample size, acquisition error, and statistical significance require a sampling model. Conditioning on successful late detection discards the erasure and original denominator and changes the identification problem.
