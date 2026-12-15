# Global dynamics of a scalar field between gravitating rings

[Manuscript, 27 pages](output/pdf/Q16E%20-%20Global%20dynamics%20of%20a%20scalar%20field%20between%20gravitating%20rings.pdf) · [Source](Motion.tex) · [Assumptions](math/movsetting.tex) · [Main statements](math/movresults.tex)

This study lets the two circular boundaries of [Q16.D](Rings.md) move under their own stresses, gravitational matching and field pressure. Their material actions have positive tension and nonzero surface phase momenta. The bulk field obeys exact Dirichlet conditions. The exterior is a flat cone of strictly positive opening.

## Continuation and first approach

For any nonzero initial field energy the [moving energy estimate](math/movgap.tex) and [velocity bounds](math/movcontrol.tex) keep the rings apart on every finite time interval. The estimate allows approach at infinite time. [Local continuation](math/movregularity.tex) uses smooth data compatible to all orders.

Empty rings can touch. Consider a transverse first contact and a family with initial energy $\varepsilon>0$ whose wall data are within $O(\varepsilon)$ of the empty data. The minimum gap in the encounter is of order $\varepsilon$. A [two-body reflection](math/movaddition.tex) gives the limiting outgoing velocities. With length and mass units fixed, the errors in positions, closest approach time, integrated absolute velocity differences and the two [force measures](math/movimpulse.tex) against bounded Lipschitz tests are $O(\varepsilon\log(1/\varepsilon))$. The two impulses agree even though wave shapes can lead to different instantaneous forces.

The [reduced Hamiltonian](math/movhamiltonian.tex) generates the motion in time at infinity. Mapping the annulus to a [fixed interval](math/movchart.tex) shifts the wall momenta by field terms. Dropping them would change the problem before quantization.

## Numerical and formal evidence

* [Evolution equations and sampling](math/movscheme.tex), [C solver](checks/motion_wave.c), [runner](checks/motion_runs.py), [20 integrations](checks/motion_runs.txt) and [two interpolated series](checks/motion_runs.json). Table 1 and Figure 1 are on page 24. The [validator](checks/motion_values.py) compares the display to these records and checks the limiting impulse by a separate calculation. [Output](checks/motion_values.json).
* [PCP-OS calculation](guest/Q16E_Motion.c) of an alternative impulse equation, [serial record](guest/logs/Q16E_Motion.serial), [host comparison](guest/check_motion.py) by null-vector reflection and [results](checks/motion_guest.json). The 225 cases check the algebraic limit. The time-dependent solver ran on the host. The guest shares the parent hardware.
* [Lean build plan](checks/verify_lean.py) and [receipt](checks/lean.json) include eight Motion modules. Examples include [energy algebra](lean/MotionGap.lean), [canonical identities](lean/MotionCanonical.lean), [boosts](lean/MotionBoost.lean) and [the transition interval](lean/MotionLayer.lean). See [verification scope](math/movchecks.tex).

The [standard replay](README.md) uses the saved integrations and the guest transcript. To repeat the native integrations from this directory use a C11 compiler and Python.

```text
python -IBO -X utf8 checks/motion_runs.py --cc clang
```

On the authoring Windows host the equivalent option was `--lean-clang` with the Lean 4.19.0 toolchain. The runner compares against the saved arrays with tolerances. It does not bound continuum error.

The model omits material transmission, finite response time and angular deformations. The result concerns a limit of positive-energy solutions. It does not impose a collision rule on the exactly empty system. [Physical scope](math/movdiscussion.tex).
