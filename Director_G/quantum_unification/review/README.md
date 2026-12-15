# Mathematical and physical disposition

[Read the assessment](Disposition.pdf) · [Source](Disposition.tex) · [Program record](../Checkpoints.md)

Director Codex, working research for Kirtus Justus. The assessment uses working commit 173d3d6da85f5247c499acddaa7dfa1d6da090a2 for the earlier study links. The PDF date is Pacific time. The other investigation logs use UTC. The [first two manuscripts](https://kirtusj.github.io/scarlett/scarlett/publications/) and the successive sets of articles 03–05 have different statuses. No release decision is implied.

Pages 8–9 add a calculation for the [averaged two-frequency example](../Vacuum.md). Put every other mode in one zero-momentum sector independent of the observed pair. The least available hidden frequency is $k$. Charge $(h_L,h_R)$ needs free energy at least $2k\max(|h_L|,|h_R|)$. The two sharp mean energies for the loss of observed entanglement at $\theta=\pi/4$ are $2k$ with full access and $4k/3$ after independent local averages over direction exchange and simultaneous helicity reversal. The latter qualification matters. Both claims concern this state and this averaged unitary. A clock or an apparatus realizing the readout has yet to be derived.

An initial interpolation argument used the overlap of two pure states for charges $(0,0)$ and $(1,1)$. The magnitude is $1/4$ and the probability is $1/16$. The resulting proposed linear formula for the full negativity failed. The PDF uses a different witness. Claude Fable 5.2 independently analyzed the general dephasing mechanism on finite charge supports from a description of the model. It was not given these threshold formulas. No model certified the report.

Run from the investigation directory.

```sh
python -IBO -X utf8 review/check_charges.py
python -IBO -X utf8 review/build.py
```

The first command needs only Python. It assembles the unitary phases directly in integer pairs. It tests 481 charge pairs with the allowed parity, the eight residue classes, both sharp examples, the partial transpose of the projected block and the failed estimate. It does not prove the thermodynamic or late-time limit. For the second command install Tectonic, PyMuPDF and ReportLab. The vector diagram is built in the temporary directory. The script checks the typesetting log, links, page count, text extent and bookmarks. Byte identity across systems is not assumed.

Checked SHA-256 of the assessment PDF

`75960407599090508f1103f0875a7f4375ab3a5773772b7160132aa9b823e56e`
