# Can two records share a field without leaving it a useful copy?

15 December 2026 UTC · Q11 · Working study in *From Prephysical Hypotheses to Physical Models*

[Read the 54-page study](output/pdf/Q11%20-%20How%20many%20visits%20does%20a%20field-mediated%20gate%20need.pdf) · [All programmed boundaries](checks/visit_clock.json) · [Interval checker](checks/visit_clock.py) · [Verification scope](math/visitlimits.tex)

## What was being tested

A field placed between two recorded signs has to do two things at once to act as a good gate. It must supply a joint phase and shed nearly all the information it carries about the signs. Counting the contacts is meaningful only after specifying the allowed force, its gain and the controls. Here a visit is one constant force applied to exactly one qubit. A sign change or a change of address costs a new visit. There are no blank intervals.

The [vacuum law](math/visitstate.tex) follows from oscillator displacement products. The same two qubits and the same band are used in the tests below. The two finite schedules have different gains. All units are those of the stipulated Hamiltonian. No apparatus or gravitational field has been identified by these checks.

## The changes that mattered

| Original concern | Challenge and disposition |
| --- | --- |
| Three visits might suffice for an accurate Bell pair. | A [three-contact calculation](math/visitthree.tex) gives a negative partial transpose even for very short contacts. A separate [bound uniform in the gain](math/visitspeed.tex) prevents arbitrarily good Bell pairs with three. |
| A long enough interval could evade every frequency bound. | The [continuation estimate](math/visitfilter.tex) forces a duration bound when the record is exponentially small. [Counting sign changes](math/visitroots.tex) then recovers a factor of two lost by counting all boundaries. |
| Choosing the limiting duration might be as good as tuning it. | At 64 visits and $g=4$ the tuned record size is near $10^{-30.2}$. Inserting only the leading duration leaves a phase miss of about $0.03534$ radians. [Nine brackets](checks/visits.json) check the distinction. A small field displacement alone is insufficient. |
| A symmetric waveform might supply all timing corrections. | Every moment has a local minimum at the symmetric point. [Two proofs of rank](math/visitmoments.tex) work nearby. The secant determinant is positive at every admissible integer size, even when the matrix is ill conditioned. |
| A fixed ten percent clock uncertainty might force a nonzero floor. | [Off-resonant blocks](math/visitfixed.tex) and conversion to legal controls permit a power of the visit count. Conversely, a bounded holomorphic response gives a polynomial lower bound on error even with no time ceiling. The exponents need not match. |
| If every finite list of possible gains passes, the full calibration should pass. | [Two compact families](math/visitcost.tex) contradict that inference. The integer choices of phase cannot be selected independently of the whole family. A single continuous gain interval already has a phase floor. |

## Inspecting a finite result

For a uniform band on $[0,1]$ the [191-visit schedule](checks/visit_clock.json) at $g=32$ has a worst normalized Choi infidelity below $0.00006225$ for a shared dilation $0.9\le\lambda\le1.1$. Allow another tick of independent motion at each programmed boundary, including the stop, and the bound becomes $0.000080$. One tick is $10^{-10}$ in nominal time units. No comparison here attributes the improvement over the 119-visit schedule solely to the count.

The certificate uses all settings in the interval, via Taylor remainders and 4096 closed subintervals. The search used a numerical nonlinear root solve at two or three clock settings. The search cannot certify the result. Reversing the first force preserves the record size and changes the interaction phase. The resulting fidelity with the requested gate is below $0.006$. See [the explicit formula and test](math/visitdata.tex).

Run in this directory with Python and python-flint available. The checked installation used python-flint 0.9.0. The JSON is generated deterministically by adding `--save` followed by an output path to either host command.

```text
python -IBO -X utf8 checks/visits.py
python -IBO -X utf8 checks/visit_clock.py
python -IBO -X utf8 guest/check_visits.py
```

The [PCP-OS program](guest/Q11_Visits.c) directly integrates the signs on finite-field angle grids. For $n$ positive angle intervals, the first nonzero moment of the sign $u_n$ is $(-1/4)^{n-1}$. Indeed the highest sine in $x^{n-1}dx$ has coefficient $(-1)^{n-1}2^{1-2n}$ in the angle variable, and the absolute sine integrates to two. The [host verifier](guest/check_visits.py) uses this closed form for the two controls, including division by two, and the difference of the two primitive integrals divided by four. Only the algebraic angle identities are reduced modulo the prime. Agreement is a consistency check. It is not an estimate of real accuracy. The [serial output](guest/logs/Q11_Visits.serial) and [record](guest/logs/Q11_Visits.json) come from the same physical host as the other work.

## Independent challenges

Gemini Neon in Gemini Desktop and Claude Fable in Claude Code received individual mathematical questions. Some requested a proof from the definitions. Others explicitly asked for attacks on a proposed argument. They did not jointly adjudicate the text.

- Neon derived a second sign-sensitive extrapolation argument and independently recovered the moment Gram determinant. Its objection to the phrase “open image” was correct. One needs local freedom away from the symmetric point. The assertion that the leading determinant term alone suffices in all unequal directions would need more control on the remainder. The study uses one fixed ray.
- Fable reconstructed the short-time expansion and identified the risk of multiplying uncontrolled errors by divergent factors. The fixed point uses the exact finite integrals and applies the inverse derivative matrix before rescaling. Fable also stressed that a linear Poisson identity alone cannot bound the accuracy. The proof takes the logarithm of a normalized analytic difference.
- The claim that spectral shaping could give arbitrarily high powers at fixed clock width fails the analytic lower bound. The suggestion that the cell construction needs four intervals also fails. Two interior cuts divide a cell into at most three pieces including any required reset at its start.
- Neon independently found the finite-family criterion and a geometric sequence of gain errors giving an exact floor. The first family in the study uses slower, almost harmonic convergence. The geometric example is credited separately.

## What would change the answer

A non-vacuum preparation can change both the response and the observable dephasing. Allowing direct joint interactions, simultaneous forces, a known discrete spectrum, an adaptive calibration trial, lower limits on switch spacing or interventions during a visit changes the optimization. The [prior work discussion](math/visitrefs.tex) separates the benchmarks from the results claimed here.

The immediate physical test is to derive a band and a gain in an interacting field with a preparation restricted by energy. A single law can work on the vacuum and fail on other states obeying the same macroscopic restrictions. This remains an independent obligation of the program.
