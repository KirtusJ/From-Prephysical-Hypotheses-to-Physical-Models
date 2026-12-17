"""Check the companion research files and optionally compare a fresh typesetting.

Use an independent checksum of the manifest or a named Git commit as the anchor.
These checks address artifact identity and layout, never scientific truth.
"""
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from xml.sax.saxutils import escape

import pymupdf as pdf

ROOT = Path(__file__).resolve().parent

PAPERS = [
    ("masses/archive/F0/Masses", 11, "341f7d6e38b01c02681b2796755e52616fcef9b1ade945eb8ede1aa77d5711c1"),
]

def require(test, what):
    if not test:
        raise ValueError(what)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def inventory():
    files = {}
    for line in (ROOT / 'SHA256SUMS').read_text(encoding='utf8').splitlines():
        key, name = line.split("  ")
        require(re.fullmatch(r"[0-9a-f]{64}", key), "hash")
        require(re.fullmatch(r"(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_-]+\.(?:py|tex|pdf|md|c|h|serial|json|csv)", name), "entry")
        require(name not in files, "duplicate")
        files[name] = key
    disk = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file()
            and p != ROOT / 'SHA256SUMS' and '__pycache__' not in p.parts}
    require(set(files) == disk, "inventory mismatch")
    for name, key in files.items():
        require(sha(ROOT / name) == key, "content mismatch " + name)
    print(len(files), "checked entries. Manifest SHA-256", sha(ROOT / "SHA256SUMS"))


def sources(tex):
    text = tex.read_text(encoding='utf8')
    require(not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text), 'control character')

    def names(pattern):
        return re.findall(pattern + r'{([^{}]+)}', text)
    keys = names(r'\\bibitem')
    cited = {k for group in names(r'\\cite') for k in group.split(',')}
    require(len(keys) == len(set(keys)) and set(keys) == cited, "citation keys")
    labels = names(r'\\label')
    refs = [v for v in names(r'\\(?:ref|eqref|thref|appref|secref|prref|lemref)') if v != '#1']
    require(len(labels) == len(set(labels)) and not (set(refs) - set(labels)), "references")
    urls = sorted(set(names(r'\\href')))
    require(all(u.startswith('https://') for u in urls), "non-HTTPS link")
    print(len(keys), 'citations,', len(labels), 'labels,', len(urls), 'external URLs')
    return urls


def pages(path, urls):
    found = set()
    stamp = []
    links = 0
    with pdf.open(path) as doc:
        require(not doc.is_encrypted and doc.page_count >= 3, "incomplete")
        toc = doc.get_toc()
        require(all(1 <= t[2] <= len(doc) for t in toc), "bookmark destination")
        for i, page in enumerate(doc):
            require(abs(page.rect.width - 595) < 1 and abs(page.rect.height - 842) < 1, "format")
            text = page.get_text()
            require(len(text) > 120 and not re.search(r"[\x00\ufffd]|[?]{2}|[A-Za-z]:[\\/]Users", text),
                    "missing text or local URI on " + str(i+1))
            for x0, y0, x1, y1, *_ in page.get_text("blocks"):
                require(39 < x0 < x1 < 556 and 22 < y0 < y1 < 813, (i+1, x0, y0, x1, y1))
            for font in page.get_fonts():
                require(doc.extract_font(font[0])[-1], "unembedded font")
            refs = []
            for a in page.get_links():
                links += 1
                if a['kind'] == pdf.LINK_URI:
                    found.add(a['uri'])
                    refs.append(a['uri'])
                else:
                    require(0 <= a.get('page', -1) < len(doc), ('unresolved destination', a))
                    refs.append((a.get('nameddest'), a['page']))
            pix = page.get_pixmap(matrix=pdf.Matrix(1.5, 1.5), alpha=False)
            stamp.append((text, refs, hashlib.sha256(pix.samples).hexdigest()))
        require(found == set(urls), "source and PDF URLs differ")
        print(len(doc), "pages,", links, "links,", len(toc), "bookmarks")
    return stamp, toc


def rebuild(tex, urls, original):
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        src = tmp/'source'
        src.mkdir()
        shutil.copyfile(tex, src/tex.name)
        env = os.environ.copy()
        cfg = tmp / 'fonts.xml'
        cfg.write_text('<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">'
                       '<fontconfig><cachedir>' + escape((tmp/'cache').as_posix()) +
                       '</cachedir></fontconfig>', encoding='utf8')
        env['FONTCONFIG_FILE'] = str(cfg)
        subprocess.run(['tectonic', '--only-cached', '--keep-logs', '--outdir',
                        str(tmp), tex.name], cwd=src, env=env, check=True)
        log = (tmp/(tex.stem+'.log')).read_text(encoding='utf8', errors='replace')
        concerns = [s for s in log.splitlines() if re.search(
            r'Warning:|undefined|Overfull|Underfull|Missing character|^!', s, re.I)]
        require(not concerns, concerns[:10])
        output = pages(tmp/(tex.stem+'.pdf'), urls)
        require(output == original, "text, bookmarks, link targets or rendered pages differ")
        print("Rebuild matches on text, bookmarks, link targets and 108 dpi pixels.")


def run(script, token, *args):
    path = ROOT / script
    result = subprocess.run([sys.executable, "-IBO", "-X", "utf8", path.name, *args],
                            cwd=path.parent, check=True, capture_output=True,
                            text=True, encoding="utf8", timeout=150)
    require(token in result.stdout, script + " output")
    print("Checked", script, token)


if __name__ == "__main__":
    require(sys.argv[1:] in ([], ["--rebuild"]), "usage: verify.py [--rebuild]")
    inventory()
    for name, count, key in PAPERS:
        pdf_file = ROOT / (name + ".pdf")
        tex_file = pdf_file.with_suffix(".tex")
        require(sha(pdf_file) == key, "PDF identity")
        links = sources(tex_file)
        original = pages(pdf_file, links)
        require(len(original[0]) == count, "page count")
        if sys.argv[1:]:
            rebuild(tex_file, links, original)
    run("masses/replay.py", "97 calculations")
    run("masses/Gauge.py", "0.836293")
    run("masses/Floor.py", "reordered singular values passed")
    run("masses/EXPB/check.py", "112 bounded exponents", "v2")
    run("masses/POWB/check.py", "102 powers 25 adverse refusals", "Run1")
    run("masses/Ratio.py", "356263076889093 356263076889196")
    run("masses/Sensitivity.py", "1326814459623")
    run("lines/Lines/check.py", "137 rows verified", "Run1")
    run("lines/Orbits/check.py", "1929 lifts, 148 with several orbits, 168 fully merged", "Run1")
    run("Reader.py", "Projected mass floor 256/263 actual 1")
    print("Companion archive checks passed")
