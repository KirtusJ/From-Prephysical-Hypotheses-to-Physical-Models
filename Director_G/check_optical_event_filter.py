"""Read the 101 bins of Chakraborti et al., Fig. 5, from the authors' vector PDF.

Requires PyMuPDF. Areas are weights in the published resampled histogram.
The interval for a tail assigns the single straddling bin to neither/all.
"""
from hashlib import sha256
from pathlib import Path
import pymupdf


def rgb(color):
    return tuple(round(255 * channel) for channel in color) if color else ()


def run():
    path = Path(__file__).parent / "reading/history_event_filter/Chakraborti-Sorkin-Sinha-2026.pdf"
    assert sha256(path.read_bytes()).hexdigest() == "1bfb5f950501f9c03aa70c40f85ed7d49ae2b5012747cc6e6cc29854f17991fe"
    with pymupdf.open(path) as pdf:
        page = pdf[16]
        assert page.search_for("Figure 5:")
        plot = page.get_drawings()
        # These published vertical reference lines mark the classical bound and the ideal.
        def marker(color):
            return next(obj["rect"].x0 for obj in plot if rgb(obj["color"]) == color
                        and obj["rect"].width == 0 and obj["rect"].height > 200)
        left, right = marker((34, 139, 34)), marker((255, 0, 0))
        for label, x in (("1.00",left), ("1.25",right)):
            rect = page.search_for(label)
            assert any(abs((b.x0 + b.x1)/2 - x) < .05 for b in rect)
        def value(x):
            return 1 + .25 * (x-left)/(right-left)
        bars = sorted((obj["rect"] for obj in plot if rgb(obj["fill"]) == (178,34,34)
                       and obj["rect"].y1 > 300), key=lambda b: b.x0)
        assert len(bars) == 101 and len({round(b.y1, 3) for b in bars}) == 1
        assert all(abs(b.x1-c.x0) < .0002 for b,c in zip(bars,bars[1:]))
        area = sum(b.width*b.height for b in bars)
        bins = [(value(b.x0),value(b.x1),b.width*b.height/area) for b in bars]

    def quantile(q):
        partial = 0
        for lo,hi,weight in bins:
            partial += weight
            if partial >= q:
                return lo,hi
        raise ValueError(q)
    for q,reported in ((.1587,1.153),(.5,1.172),(.8413,1.185)):
        lo, hi = quantile(q)
        assert lo-.0005 <= reported <= hi+.0005
        print(f"{q:g} quantile in [{lo:.6f}, {hi:.6f}]")
    for copies in (3,4,5,6):
        threshold = (1 + 3**(1/copies))/2
        lower = sum(m for lo,hi,m in bins if lo > threshold)
        upper = sum(m for lo,hi,m in bins if hi > threshold)
        print(f"{copies} copies, threshold {threshold:.7f}, histogram area {lower:.6f} to {upper:.6f}")
        if copies == 4:
            assert .7890 < lower < .7892 and .8020 < upper < .8023


if __name__ == "__main__":
    run()
