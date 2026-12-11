"""Replay the optical figures and the full Vigo count tables for the G6 partial candidate.

Needs PyMuPDF and NumPy. Pass the Schwindt preprint, the Ma v2 preprint, and the
two original counts.npy and counts2.npy files in that order. See README.md.
"""
import argparse
import hashlib
from io import BytesIO
import json
from math import sqrt
from pathlib import Path
from pickletools import genops

import numpy as np
import pymupdf


def verified(path, digest):
    content = path.read_bytes()
    if hashlib.sha256(content).hexdigest() != digest:
        raise ValueError(f"Unexpected source bytes for {path}")
    return content


def margin(v, high, low, q=1.0):
    observable_low = q * (1 - low)
    return q * high + v * sqrt(observable_low / (2 - observable_low)) - 1


def crossing(increasing):
    lo, hi = 0., 1.
    if increasing(lo) > 0 or increasing(hi) < 0:
        return None
    for _ in range(60):
        mid = (lo + hi) / 2
        if increasing(mid) > 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def schwindt(path):
    doc = pymupdf.open(stream=verified(path, "9e6d5453ca61705d5484dc6b441ee9dc8a64e501029c61335b19e4d09ebf3d90"),
                        filetype="pdf")
    drawings = doc[2].get_drawings()
    # Fig. 2, left panel. The six labeled y-ticks are drawn before the data.
    tick_y = np.array([drawings[k]["rect"].y0 for k in range(2, 8)])
    scale, offset = np.polyfit(tick_y, np.arange(6) / 5, 1)
    if np.max(np.abs(scale * tick_y + offset - np.arange(6)/5)) > .001:
        raise ValueError("Figure axis calibration failed")
    result = []
    for i in range(7):
        x = drawings[9+i]["rect"].x0
        # The visibility cross consists of four black filled strokes. A filled
        # diamond and a filled triangle mark the two knowledge measurements.
        strokes = [drawings[k]["rect"] for k in range(410+4*i, 414+4*i)]
        crosses = strokes[0]
        for bounds in strokes[1:]:
            crosses = crosses | bounds
        marks = [crosses, drawings[438+9*i]["rect"], drawings[501+7*i]["rect"]]
        measurements = []
        for mark, first in zip(marks, [17, 45, 73]):
            center = (mark.y0 + mark.y1) / 2
            if abs((mark.x0 + mark.x1) / 2 - x) > .15:
                raise ValueError("Mismatch between symbol and plate-angle tick")
            caps = [drawings[first+2*i]["rect"], drawings[first+14+2*i]["rect"]]
            if any(abs((cap.x0+cap.x1)/2-x) > .15 or cap.height > .01 for cap in caps):
                raise ValueError("Error-bar caps do not match the data point")
            points = [scale*y+offset for y in (center,caps[0].y0,caps[1].y0)]
            if abs(points[0] - (points[1]+points[2])/2) > .002:
                raise ValueError("Marker and cap midpoint disagree")
            measurements.append(tuple(map(float,points)))
        (v,vmax,vmin), (h,hmax,hmin), (l,lmax,lmin) = measurements
        row = {"angle_deg": 7.5*i, "V_center_upper_lower": [v,vmax,vmin],
               "K_opt_center_upper_lower": [h,hmax,hmin], "K_HV_center_upper_lower": [l,lmax,lmin]}
        # Use only physical central estimates. Values of bars outside [0,1]
        # are truncated at the physical limit, without assigning confidence.
        row["margin_using_opt_as_high"] = margin(v,h,l)
        row["adverse_cap_margin"] = margin(max(0,vmin),max(0,hmin),min(1,lmax))
        if h >= l and row["margin_using_opt_as_high"] > 0:
            row["sufficient_common_yield_above"] = crossing(lambda q: margin(v,h,l,q))
            row["relative_knowledge_yield_in_balanced_counterfeit"] = (1-v)/h
            row["relative_common_tag_transmission"] = (1-v)*(1-h)/(v*h)
        result.append(row)
    return result


def tran(path, digest):
    stream = BytesIO(verified(path,digest))
    if np.lib.format.read_magic(stream) != (1,0):
        raise ValueError("Unexpected NumPy header")
    _, _, dtype = np.lib.format.read_array_header_1_0(stream)
    if not dtype.hasobject:
        raise ValueError("Expected an object-array statistics file")
    tokens = [(op.name,arg) for op,arg,_ in genops(stream.read())]
    table = {}
    for i,(op,value) in enumerate(tokens):
        if op == "BINUNICODE" and value in ("00","01","10","11"):
            j = i+1
            while tokens[j][0] in ("BINPUT","LONG_BINPUT","MEMOIZE"):
                j += 1
            kind,n = tokens[j]
            if kind not in ("BININT","BININT1","BININT2") or value in table:
                raise ValueError("Unexpected histogram representation")
            table[value] = n
    if set(table) != {"00","01","10","11"} or sum(table.values()) != 8192:
        raise ValueError("Incomplete hardware table")
    a,b,c,d = (table[k] for k in ("00","01","10","11"))
    return {"counts":table,"P_signal0_given_mark0_mark1":[a/(a+b),c/(c+d)],
            "P_signal0":(a+c)/8192,"parity":(a-b-c+d)/8192}


def ma(path):
    doc = pymupdf.open(stream=verified(path,"f23631be55f1be074c185662f6f794472bf6673f750b1381df02b2d79d5f2c36"),
                        filetype="pdf")
    paths = doc[3].get_drawings()
    # Fig. 3, R-conditioned panel, right axis. Seven large ticks, every 50 counts.
    ticks = sorted((p["rect"].y0 for p in paths if p["type"] == "s"
                    and 431.5 < p["rect"].x0 < 432 and 1.8 < p["rect"].width < 2
                    and p["rect"].height < .01 and 181 < p["rect"].y0 < 280),reverse=True)
    if len(ticks) != 7:
        raise ValueError("Ma axis calibration failed")
    counts = {}
    for color in ("black","red"):
        centers = []
        for p in paths:
            if p["type"] != "fs":
                continue
            rgb = p["fill"]
            x,y = (p["rect"].tl+p["rect"].br)/2
            is_color = rgb == (0,0,0) if color=="black" else rgb[0]>.9 and rgb[1]<.2
            if is_color and 181 < y < 280 and 305 < x < 430:
                centers.append((x,y))
        if len(centers) != 15:
            raise ValueError("Missing phase position")
        y = np.array(sorted(centers))[:,1]
        points = np.polyval(np.polyfit(ticks,np.arange(7)*50,1),y)
        rounded = np.rint(points).astype(int)
        for omit in range(7):
            keep = np.arange(7) != omit
            coefs = np.polyfit(np.array(ticks)[keep],(np.arange(7)*50)[keep],1)
            if not np.array_equal(np.rint(np.polyval(coefs,y)),rounded):
                raise ValueError("Count reconstruction depends on one axis tick")
        counts[color] = rounded.tolist()
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ["schwindt_pdf","ma_pdf","z_counts","x_counts"]:
        parser.add_argument(key,type=Path)
    args = parser.parse_args()
    report = {"label": "G6 candidate ontology — givens and stipulations | record-read attack",
              "Schwindt_Fig2_graphical": schwindt(args.schwindt_pdf),
              "Ma_Fig3_R_herald_graphical": ma(args.ma_pdf),
              "Tran_Vigo_Z": tran(args.z_counts,"32c3ddacdb1476db9234bd41318c2650497a1ac9e5d31de694c46c06d3347895"),
              "Tran_Vigo_X": tran(args.x_counts,"cdd4cd90545216c9e9c157303d5914240e7715f01835129b2a9af8ecf67e384c")}
    print(json.dumps(report,indent=2))


if __name__ == "__main__":
    main()
