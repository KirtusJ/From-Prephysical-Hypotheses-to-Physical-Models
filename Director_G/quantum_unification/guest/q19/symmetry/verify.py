"""Q19.C. Exact host replay of the three coordinate tests. Python 3.10+."""
from hashlib import sha256
from itertools import product, combinations_with_replacement
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "Q19C_Symmetry"
PINS = {
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "24af5043bf2236e10e0a20ae64dd93d338a46ed122ea90a52c8ccbb4c53a89f9",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


def terms(mode, i, j):
    # Coefficients of s^p from the adapted-frame restricted Hessian. At
    # proper time zero the spatial scale is s^(-r) and physical field s^d.
    r,d = [(1,1), (1,0), (0,-1)][mode]
    x,z,u,v = [[int(a in (i,j)) for a in (k,k+1)] for k in (0,2,4,6)]
    X = 2*sum(t*t for t in x)
    Z = 2*sum(t*t for t in z)
    # C(s)=|u+v/s|^2. Keep each Laurent monomial separately.
    C = [(a*b, -k-l) for p,q in zip(u,v)
         for k,a in enumerate((p,q)) for l,b in enumerate((p,q))]
    mass = [(X,-r), (-Z,r)] + [(-a,p+r) for a,p in C]
    cross = [(-X,d-r), (Z,d+r)]
    tune = [(a,p+2*d+r) for a,p in C]

    def data(monomials):
        return (4*sum(a for a,p in monomials), 4*sum(a*p for a,p in monomials))

    out = data(mass)+data(cross)+data(tune)+data(mass+cross+tune)
    need(out[-2] == 0, ("critical value", mode, i,j))
    need(out[-1] == 4*d*(-X+Z+2*sum(a for a,p in C)), "derivative")
    return out


def symbol_check():
    # h=(v,Jv), curl symbol xi_1 Jv - xi_2 v. Check its Gram matrix.
    count = 0
    for a,b in product(range(-4,5), repeat=2):
        v,w = (-b,-a), (a,-b)
        for i,j in product((0,1), repeat=2):
            need(v[i]*v[j]+w[i]*w[j] == (a*a+b*b)*(i == j), "angular symbol")
        count += 1
    return count


def expected():
    rows, controls = [], [[],[],[]]
    for mode in range(3):
        for i,j in combinations_with_replacement(range(8), 2):
            values = terms(mode,i,j)
            rows.append("Q19C "+" ".join(map(str, (mode,i,j)+values)))
            controls[mode].append(values[-1])
    field, diffeo, frozen = controls
    need(not any(diffeo), "pure coordinate variation must vanish")
    need(all(a == -b for a,b in zip(field,frozen)), "frozen metric changes sign")
    need(terms(0,0,0)[-1] == -8 and terms(0,2,2)[-1] == 8
         and terms(0,0,2)[-1] == 0, "null diagonal does not imply a radical")
    # A vanishing diagonal for e0+e2 still pairs nontrivially with e0.
    mixed = (terms(0,0,0)[-1]+terms(0,0,2)[-1]-terms(0,2,2)[-1])//2
    need(mixed == -8, "mixed pair")
    print("Physical derivatives negative / zero / positive",
          *(sum(cond(t) for t in field) for cond in (lambda x:x<0,lambda x:x==0,lambda x:x>0)))
    print("Pure coordinate derivatives zero. Sign reversals when freezing the metric",
          sum(a != b for a,b in zip(field,frozen)))
    return rows+["Q19C fail 0"]


def read_guest():
    base = ROOT/"logs"/APP
    raw = base.with_suffix(".serial").read_bytes()
    meta = json.loads(base.with_suffix(".json").read_text(encoding="utf8"))
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "receipt")
    need(all(meta[k] == v for k,v in PINS.items()), "guest inputs")
    need(sha256((ROOT/(APP+".c")).read_bytes()).hexdigest() == meta["source"], "source")
    need(sha256(raw).hexdigest() == meta["serial"], "serial")
    s = raw.decode()
    need(s.count(meta["kernel"]+" (measured; equal") == 1, "kernel")
    need(s.count("starting Research (9048 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("Q19C ")]
    need(payload == meta["payload"], "metadata disagreement")
    return payload


def compare(rows, want):
    need(len(rows) == len(want), "row count")
    for i,(actual, expected_row) in enumerate(zip(rows,want)):
        need(actual == expected_row, ("guest mismatch", i, actual, expected_row))


def main():
    want = expected()
    rows = read_guest()
    compare(rows,want)
    changes = [rows[:-1], rows+[rows[0]], rows[::-1]]
    for i,row in enumerate(rows):
        for j,token in enumerate(row.split()):
            if token.lstrip("-").isdigit():
                fields = row.split()
                fields[j] = str(int(token)+1)
                changes.append(rows[:i]+[" ".join(fields)]+rows[i+1:])
    for seq in changes:
        try:
            compare(seq,want)
        except ValueError:
            continue
        raise ValueError("mutation accepted")
    print(f"Matched {len(rows)-1} guest rows and clean exit. Rejected {len(changes)} mutations.")
    print("Checked", symbol_check(), "angular symbol controls.")


if __name__=="__main__":
    main()
