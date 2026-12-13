"""Recompute gauge and matter time-series correlations from Saner et al., source data v1.

Run with paths to the Fig. 3 and Fig. 4 XLSX files in that order. Standard library only.
"""
import argparse
import hashlib
import posixpath
from pathlib import Path
from statistics import correlation
from xml.etree import ElementTree as ET
from zipfile import ZipFile

FIG3 = "35517eabddcf4f5c689a1fa0cb7bf2f999edf6a16de75f5e24fc90f8e8d82d88"
FIG4 = "7e251f74a8570cd2845de3dc64afbb8dcbbee057f2a50d2926d7921acdb5ebc0"


def measured_tables(path, expected_hash, selected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected_hash:
        raise ValueError(f"Unexpected source bytes in {path}")
    with ZipFile(path) as archive:
        rels = ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
        targets = {r.get("Id"): r.get("Target") for r in rels}
        book = ET.fromstring(archive.read("xl/workbook.xml"))
        out = {}
        for sheet in book.findall(".//{*}sheet"):
            name = sheet.attrib["name"]
            if name not in selected:
                continue
            rid = next(v for k,v in sheet.attrib.items() if k.endswith("}id"))
            target = targets[rid]
            filename = target.lstrip("/") if target.startswith("/") else posixpath.normpath("xl/"+target)
            rows = ET.fromstring(archive.read(filename)).findall(".//{*}row")
            headings = {cell.attrib["r"][:-1]: cell.findtext(".//{*}t") for cell in rows[0]}
            out[name] = [{headings[c.attrib["r"].rstrip("0123456789")]: float(c.findtext("{*}v"))
                          for c in row if c.findtext("{*}v") is not None} for row in rows[1:]]
        assert set(out) == set(selected)
        return out


def correlations(a,b,spin):
    return tuple(correlation(x,y) for x,y in ((spin,a),(spin,b),(a,b)))


def replay(first, second):
    channels = ("n_m1","n_m2","spin")
    fig3 = measured_tables(first,FIG3,channels)
    keyed = []
    for name, col in zip(channels,("n_m1","n_m2","s_tilde_x")):
        tab = {(r["Jt_over_pi"],r["h_over_J"]):r[col] for r in fig3[name]}
        assert len(fig3[name]) == len(tab) == 1891
        keyed.append(tab)
    keys = sorted(keyed[0])
    assert all(sorted(tab)==keys for tab in keyed)
    assert len({k[0] for k in keys})==61 and len({k[1] for k in keys})==31
    corr = correlations(*([tab[k] for k in keys] for tab in keyed))
    assert tuple(round(c,6) for c in corr) == (-0.779490,0.782930,-0.839464)
    print("Single link, 1891 field/time settings", corr)
    fig4 = measured_tables(second,FIG4,("phi_plus_exp","psi_plus_exp"))
    for prep, expected in [("phi_plus",(0.882802,-0.883123,-0.867468)),
                           ("psi_plus",(0.166142,0.023444,-0.189925))]:
        rows = fig4[prep+"_exp"]
        assert len(rows)==len({r["x_"+prep+"_exp"] for r in rows})==51
        series = [[r[k] for r in rows] for k in ("p_"+prep+"_m1","p_"+prep+"_m2","sxx_"+prep)]
        result = correlations(*series)
        assert tuple(round(c,6) for c in result)==expected
        print(prep, "51 measured time points", result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fig3",type=Path)
    parser.add_argument("fig4",type=Path)
    args = parser.parse_args()
    replay(args.fig3,args.fig4)
