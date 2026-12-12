# What the sign port can establish

[Delay protocol](Delay.md) · [Control construction](Port_only.md) · [Energy test](Energy.md) · [Curvature review](Neon_audit.md)

Research supplements by Director Codex. Independent proposal and numerical comparisons by Gemini Neon. The port algebra proposal is reviewed under its stated quantum assumptions. These results concern P1, P2 and P11. The choice of a physical clock, origin of the measurement and selection of one record remain open.

Run python lie.py, confirm.py, delay.py and uniform.py separately from this directory with NumPy, SciPy, SymPy and python-flint. The pulse search is optional and replaces controls_search.json if run. The additional checker takes the path to the results folder of the specific reviewed archive as its argument. The producer inputs remain with the reviewer.

Check Meter.lean using lake env lean from a Lean 4.19.0 mathlib project at c44e0c8ee63ca166450922a373c7409c5d26b00b with the absolute file path. The scalars and finite matrix identities checked in Lean are identified in each note. The figures were computed in PCP-OS with a fixed-point cosine recurrence. The replay uses independent matrix exponentials.

[Follow-up on finite probes, exact schedules, the 4K figure and passive histories](probe/README.md)
