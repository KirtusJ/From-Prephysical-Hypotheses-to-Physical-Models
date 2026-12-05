"""Build the illustrated working copy from committed manuscript and figure objects.

Run inside the paper's Git checkout with Tectonic on PATH:
    python build_reader.py OUTPUT_DIRECTORY
Both source commits must be present locally. Refuses to overwrite an existing draft.
"""
from pathlib import Path
import subprocess
import sys

source_commit = "a9a9e10ddec2120ed8d46087c8e0c14affd56b2c"
figure_commit = "d43795869e5a593184089c1f7c47f354d2505ab2"


def blob(commit, path):
    return subprocess.check_output(["git", "show", f"{commit}:{path}"])


def replace_once(source, before, after):
    if source.count(before) != 1:
        raise ValueError(f"Expected one occurrence of {before!r}")
    return source.replace(before, after)


def build(output):
    output.mkdir(exist_ok=False, parents=True)
    paper = blob(source_commit, "Director_Z/papers/write_only_records/manuscript.tex").decode()
    paper = replace_once(paper, r"\usepackage{hyperref}",
                         "\\usepackage{graphicx}\n\\usepackage[hidelinks]{hyperref}")
    heading = r"\begin{proposition}[Five steps are the least]"
    figure = r"""\clearpage
\begin{figure}[ht]
\centering\includegraphics[width=.88\linewidth]{w5_readout.pdf}
\caption{Five steps, balanced launch and zero site potential. Left: both position
histograms coincide. Right: the joint quantum probability minus the classical
probability per launch for the three-bit W5 readout. Masks 1 and 2 label
prefixes $LR$ and $RL$. Every other joint outcome has zero excess.}
\end{figure}
"""
    paper = replace_once(paper, heading, figure + heading)
    paper = replace_once(paper, r"\begin{thebibliography}{99}",
                         r"\begin{thebibliography}{99}\small\setlength{\itemsep}{1pt}\setlength{\parsep}{0pt}\enlargethispage{2\baselineskip}")
    paper = replace_once(paper, r"\section*{Acknowledgments}", r"""\section*{Acknowledgments}
Kirtus Justus is the author. Claude (Anthropic), OpenAI Codex and OpenAI GPT systems
assisted with drafting, calculation and review.""")
    (output/"w5_readout.pdf").write_bytes(
        blob(figure_commit,"Director_G/finite-record-paper/w5_readout.pdf"))
    (output/"manuscript.tex").write_text(paper,encoding="utf8")
    subprocess.run(["tectonic","--keep-logs","manuscript.tex"],cwd=output,check=True)


if __name__ == "__main__":
    build(Path(sys.argv[1]).resolve())
