"""Q22.A. Compare direct action variations to the null-pair decomposition."""
import hashlib
import json
import re
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "Q22A_Energy"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(test, why):
    if not test:
        raise RuntimeError(why)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fields(j):
    def e(i, p):
        return ((j+3)*(p+2)*(i+1)+i*i+7*p+3*j+p*p+(j//11)*(i+2*p+3)) % 11 - 5
    # Species rows U0..3 and Fij in lexicographic order. Columns uv, ux, uy, vx, vy, xy.
    rows = [[0]*6 for _ in range(10)]
    h_uv = h_uu = 0
    if j < 48:
        if j < 36:
            h_uv = sum(e(i,p)**2 for i in range(4) for p in (8,9))
            h_uu = sum(e(i,7)**2 for i in range(4))
            keep = range(6)
        else:
            keep = [(1,2,3,4),(0,5),(1,2),(3,4)][j%4]
        for i,row in enumerate(rows):
            for p in keep:
                row[p] = e(i,p)
    elif j < 60:
        n = 16*(j-47)
        rows[0][1] = rows[1][3] = 2*n
        rows[7][1] = rows[8][1] = -n
        rows[5][3] = rows[6][3] = n
        rows[2][0] = rows[3][0] = 12
        rows[4][0] = -12
    else:
        r = 2*(j-59)
        rows[0] = [r,1,0,-r*r//2,0,0]
        rows[1] = [0,0,1,0,r*r//2,r]
        rows[4][4] = j%2
    return (*zip(*rows),h_uv,h_uu)


def alt(x,z,w):
    return sum(x[a]*(z[b]*w[c]-z[c]*w[b])
               for f,(i,j) in enumerate(combinations(range(4),2),4)
               for a,b,c in ((f,i,j),(i,j,f),(j,f,i)))


def norm2(v):
    return sum(r*r for r in v)


def case(j):
    x,a,c,b,d,y,h_uv,h_uu = fields(j)
    q2, ax = norm2(x)+norm2(y), norm2(a)+norm2(c)
    gram = xy = ac = 0
    for i in range(10):
        for l in range(10):
            g = (-x[i]*x[l]+y[i]*y[l]-a[i]*b[l]-b[i]*a[l]-c[i]*d[l]-d[i]*c[l])
            star = x[i]*y[l]+y[i]*x[l]-a[i]*d[l]-d[i]*a[l]+c[i]*b[l]+b[i]*c[l]
            gram += g*g+star*star
            xy += g*(x[i]*x[l]+y[i]*y[l])
            ac += g*(a[i]*a[l]+c[i]*c[l])
    cubic = alt(x,a,b)+alt(x,c,d)
    uv = (q2,2*cubic,2*gram-4*xy,h_uv)
    uu = (2*ax,4*alt(y,a,c),-8*ac,2*h_uu)
    # The decomposable bivector and the uniform bound in a possibly boosted frame.
    dot = lambda v,w: sum(r*s for r,s in zip(v,w))
    wedge2 = (ax*(norm2(b)+norm2(d))-(dot(a,b)-dot(c,d))**2
              -(dot(a,d)+dot(c,b))**2)
    need(3*cubic*cubic <= 4*norm2(x)*wedge2, "alternating contraction")
    need(max(0,2*wedge2-gram)**2 <= 4*gram*q2*q2, "boost bound")
    if q2 == 0:
        need(uv[1] == 0 and uv[2] == 2*gram, "saturation")
    if j >= 60:
        need(gram == 4*(j%2), "null rotation")

    # Physical fields divided by den, kappa=3. Common factor 2*den^4.
    def stress(row, den, lam):
        return (row[0]+row[3])*den**2+3*row[1]*den+lam*row[2]

    den = 2**16
    for lam in (3,9,24):
        need((400*lam)**2*gram <= den**4, "domain")
        need(stress(uv,den,lam) >= 0 and stress(uu,den,lam) >= 0, "energy")
    if 48 <= j < 60:
        n = 16*(j-47)
        need(3*cubic*cubic == 4*norm2(x)*wedge2 > 0, "sharp comass")
        for lam in (2,3,4):
            value = stress(uv,n*n,lam)
            exact = 2*((72*lam-24*9)*n**4+6912*lam*81)
            need(value == exact and (value < 0) == (lam < 3), "sharp threshold")
            need(stress(uu,n*n,lam) > 0, "separate NEC")
    return j,gram,*uv,*uu


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("Q22A ")]


def check(meta, data, rows):
    need(all(meta[k] == v for k, v in PINS.items()), "configuration")
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "run")
    need(meta["source"] == digest((HERE/(APP+".c")).read_bytes()), "source")
    need(meta["serial"] == digest(data), "serial")
    serial = data.decode(errors="replace")
    need("UEFI v" in serial and "display: Bochs, 1920x1080" in serial, "display")
    need(meta["kernel"]+" (measured; equal" in serial, "kernel")
    need(re.fullmatch("[0-9a-f]{64}", meta["elf"]) and
         re.search(r"starting Research \(\d+ bytes, SHA-256 "+meta["elf"]+r"\)", serial),
         "program")
    need(serial.count("Research ended") == 1 and "Research ended DONE: exit 0 " in serial
         and "ended FAULT" not in serial and "KERNEL STOPPED:" not in serial, "exit")
    need(payload(data) == meta["payload"] == rows, "component mismatch")


def mutations(meta, data, rows):
    changes = [("Q22A fail 0", "Q22A fail 1"), ("DONE: exit 0", "DONE: exit 1"),
               (meta["elf"], "0"*64)]
    for row in rows[:-1]:
        for j in range(1, len(row.split())):
            fields = row.split()
            fields[j] = str(int(fields[j])+1)
            changes.append((row, " ".join(fields)))
    for old, new in changes:
        need(data.count(old.encode()) == 1, "ambiguity")
        changed = data.replace(old.encode(), new.encode(), 1)
        revised = dict(meta, serial=digest(changed), payload=payload(changed))
        try:
            check(revised, changed, rows)
        except RuntimeError:
            continue
        raise RuntimeError("mutation accepted")
    return len(changes)


def main():
    stem = HERE / "logs" / APP
    meta = json.loads(stem.with_suffix(".json").read_bytes())
    data = stem.with_suffix(".serial").read_bytes()
    rows = ["Q22A " + " ".join(map(str,case(j))) for j in range(76)]
    rows.append("Q22A fail 0")
    check(meta, data, rows)
    count = mutations(meta, data, rows)
    print(f"PASS Q22.A | 76 action variations, 12 sharp families | {count} mutations rejected")


if __name__ == "__main__":
    main()
