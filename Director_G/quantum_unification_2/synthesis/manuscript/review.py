"""Check the manuscript files and optionally compare a fresh typesetting.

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
SRC = ROOT / "source"
TITLE = "Testing SU(5) multiplet content by Dirac particle production"
OWNER = "Kirtus Justus (research program director)"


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
        require(re.fullmatch(r"(?:source/)?[A-Za-z0-9_-]+\.(?:py|tex|pdf|md)", name), "entry")
        require(name not in files, "duplicate")
        files[name] = key
    disk = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file()
            and p != ROOT / 'SHA256SUMS'}
    require(set(files) == disk, "inventory mismatch")
    for name, key in files.items():
        require(sha(ROOT / name) == key, "content mismatch " + name)
    print(len(files), "checked entries. Manifest SHA-256", sha(ROOT / "SHA256SUMS"))


def sources():
    main = (SRC / "Multiplets.tex").read_text(encoding="utf8")
    parts = re.findall(r'\\input{([A-Za-z0-9_-]+)}', main)
    require(len(set(parts)) == len(parts), "repeated section")
    require(set(parts) | {"Multiplets"} == {p.stem for p in SRC.glob("*.tex")}, "sections")
    text = main + '\n'.join((SRC / (t + '.tex')).read_text(encoding="utf8") for t in parts)
    def names(pattern):
        return re.findall(pattern + r'{([^{}]+)}', text)
    keys = names(r'\\bibitem')
    cited = {k for group in names(r'\\cite(?:\[[^\]]*\])?') for k in group.split(',')}
    require(len(keys) == len(set(keys)) and set(keys) == cited, "citation keys")
    labels = names(r'\\label')
    refs = [v for v in names(r'\\(?:ref|eqref|thref|appref|secref|prref|lemref)') if v != '#1']
    require(len(labels) == len(set(labels)) and not (set(refs) - set(labels)), "references")
    urls = sorted({s.replace(r'\#','#') for s in names(r'\\href')})
    require(all(u.startswith('https://') for u in urls), "non-HTTPS link")
    require(len(keys)==22 and len(urls)>=24, "bibliography or link coverage")
    print(len(keys), 'citations,', len(labels), 'labels,', len(urls), 'external URLs')
    return urls


def pages(path, urls):
    found = set()
    stamp = []
    links = 0
    with pdf.open(path) as doc:
        require((doc.metadata['title'], doc.metadata['author']) == (TITLE, OWNER), 'metadata')
        require(not doc.is_encrypted and doc.page_count == 37, "incomplete")
        toc = doc.get_toc()
        require(toc[0][1] == 'Title and abstract' and toc[-1][1] == 'References', "bookmarks")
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


def rebuild(urls, original):
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        src = tmp/'source'
        shutil.copytree(SRC, src)
        env = os.environ.copy()
        cfg = tmp / 'fonts.xml'
        cfg.write_text('<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">'
                       '<fontconfig><cachedir>' + escape((tmp/'cache').as_posix()) +
                       '</cachedir></fontconfig>', encoding='utf8')
        env['FONTCONFIG_FILE'] = str(cfg)
        subprocess.run(['tectonic', '--only-cached', '--keep-logs', '--outdir',
                        str(tmp), 'Multiplets.tex'], cwd=src, env=env, check=True)
        log = (tmp/'Multiplets.log').read_text(encoding='utf8', errors='replace')
        concerns = [s for s in log.splitlines() if re.search(
            r'Warning:|undefined|Overfull|Underfull|Missing character|^!', s, re.I)]
        require(not concerns, concerns[:10])
        output = pages(tmp/'Multiplets.pdf', urls)
        require(output == original, "text, bookmarks, link targets or rendered pages differ")
        print("Rebuild matches on text, bookmarks, link targets and 108 dpi pixels.")


if __name__ == '__main__':
    require(sys.argv[1:] in ([], ["--rebuild"]), "usage: review.py [--rebuild]")
    inventory()
    urls = sources()
    original = pages(ROOT/'Multiplets.pdf', urls)
    if sys.argv[1:]:
        rebuild(urls, original)
