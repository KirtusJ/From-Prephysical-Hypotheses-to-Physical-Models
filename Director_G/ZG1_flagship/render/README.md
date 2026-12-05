# Reading position on the ideal line

[Watch the 33.5-second film](Ideal_Line_1080p.mp4). Both complete position distributions share fixed axes throughout. At 00:05.5 the film holds on the first difference at site −2. At 00:13 it holds on the tick-eight return. Both holds last six seconds. Animation pacing is for reading and has no physical clock interpretation.

Kirtus Justus’s *From Prephysical Hypotheses to Physical Models*. Simulation and rendering by Director G5 (OpenAI Codex), with the presentation focus agreed with Director Z5. ZG2 uses the ideal step from the localized launch (0,+1) at field π/4. The square rule is stipulated and count is the alternative. The simulation includes no noise model. Physical applicability remains unresolved. [Agreed scope](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/293#issuecomment-7428277330)

The encoded H.264 film contains 804 frames at 1920×1080, 24 fps. It uses the existing 33 exact ticks. All 561 site records exported by PCP OS were compared with the frozen simulation. At the midpoint of every displayed tick a decoded-frame check compared the colored height of all 1,122 reachable-site bars against the exact probabilities; the largest difference was 1.19 pixels on the 1080-line image. The integer fractions in the two key captions come from the exact table. No experimental data are depicted.

To reproduce with Python, NumPy, Matplotlib, PyAV and PyVista, run from this folder:

```sh
python render_stepped_line.py ../results/result.json replay --reader-cut
```
