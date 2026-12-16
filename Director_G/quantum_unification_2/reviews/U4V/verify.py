"""U4V. Enhanced visible groups, fixed canonical generator, no deformations."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations, product
from math import prod
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "U4V_Enhanced"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}
INPUTS = {
    "Classical.tsv": "7fd6f218bb149dea28911c2c531a838c9aef558ec610019de616316856f503a8",
    "Survivors.tsv": "d602eca96feb439997b99daeb4283c921e66d053f1563490af80703318ed1b49",
}


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def read_table(folder, name):
    text = (folder / name).read_text(encoding="ascii")
    need(sha256(text.encode()).hexdigest() == INPUTS[name], "U4R source " + name)
    return text.splitlines()


def models(folder):
    raw = read_table(folder, "Classical.tsv")
    sols = read_table(folder, "Survivors.tsv")
    out = []
    for row, line in enumerate(sols[1:], 1):
        k, n, case, j, kind, a, b, w, *z = line.split()
        if kind == "A4":
            continue
        vec = raw[int(n)].split()
        need(vec[0] == case and vec[2:4] == ["0", kind], "scope")
        need(kind in ("D5", "A1+A4") and len(z) == 8, "group")
        flux_checks(tuple(map(int, vec[13:77])))
        values = [row, k, n, case, int(kind != "D5"), a, b, w] + z + vec[13:45]
        out.append(tuple(map(int, values)))
    need(len(out) == 36 and len({v[2] for v in out}) == 12, "coverage")
    return out


def packed(batch):
    return ("static const int data[36][48]={\n" +
            "".join("    {" + ",".join(map(str, row)) + "},\n" for row in batch) +
            "};\n")


def roots():
    out = [p for p in product((-1, 1), repeat=8) if prod(p) == 1]
    for j, k in combinations(range(8), 2):
        for u, v in product((-2, 2), repeat=2):
            p = [0] * 8
            p[j], p[k] = u, v
            out.append(tuple(p))
    return tuple(sorted(out))


ROOTS = roots()
ID = {p: i for i, p in enumerate(ROOTS, 1)}
need(len(ID) == 240, "root count")


def dot(p, q):
    n = sum(x*y for x, y in zip(p, q))
    need(n % 4 == 0, "doubled coordinates")
    return n // 4


def combine(c, rows):
    return tuple(sum(a*x for a, x in zip(c, col)) for col in zip(*rows))


def diff(p, q):
    return combine((1, -1), (p, q))


def grade(r, axes):
    return tuple(dot(r, p) for p in axes)


def add(k, l):
    return tuple(u + v for u, v in zip(k, l))


def neg(k):
    return tuple(-i for i in k)


def root_orbit(initial, chain):
    reached = {initial}
    work = [initial]
    for p in work:
        for q in chain:
            r = combine((1, -dot(p, q)), (p, q))
            if r not in reached:
                work.append(r)
                reached.add(r)
    return reached


def flux_checks(values):
    cols = tuple(values[j:j+8] for j in range(0, 64, 8))
    totals = [0]*4
    for part in (cols[:4],cols[4:]):
        need(not any(combine((3,3,1,1),part)), "classical ray")
        need(all(sum(grade(r,part))%2 == 0 for r in ROOTS), "reference lift")
        for i in range(4):
            totals[i] -= 2*sum(dot(part[j],part[k]) for j,k in combinations(range(4),2)
                               if i not in (j,k))
    need(totals == [24]*4, "Chern data")


def unpack(v):
    row, k, n, case, extra, a_id, b_id, w_id = v[:8]
    cols = tuple(v[j:j+8] for j in range(16, 48, 8))
    z = v[8:16]
    a, b, w = (ROOTS[i-1] for i in (a_id, b_id, w_id))
    h = combine((-1, -2, -4, -3), (z, a, b, w))
    need(all(x % 6 == 0 for x in h), "bridge")
    p = tuple(x//6 for x in h)
    chain = (a, b, p, w)
    need(all(q in ID and not any(grade(q, cols)) for q in chain), "unbroken chain")
    need(all(dot(r, s) == (2 if i == j else -int(abs(i-j) == 1))
             for i, r in enumerate(chain) for j, s in enumerate(chain)), "Cartan")
    need(dot(z, z) == 30 and not any(grade(z, (a,b,w)+cols)), "hypercharge")
    ten = [(grade(r, cols), r) for r in ROOTS if grade(r, chain) == (0, 1, 0, 0)]
    deg, t = zip(*sorted(ten))
    need(len(t) == 5 and all(sum(d) % 2 == 0 for d in deg), "ten parity")
    need(combine((1,)*5, t) == combine((3, 6, 4, 2), chain), "simplex")
    need(not any(map(sum, zip(*deg))), "determinant")
    need(all(dot(x, y) == 1 for x, y in combinations(t, 2)), "simplex angles")

    # Reconstruct all roots, including the internal differences.
    gauge = root_orbit(a, chain)
    internal = {diff(r, s) for r, s in permutations(t, 2)}
    charged = []
    for r in t:
        charged.extend(root_orbit(r, chain))
    for i, j in combinations(range(5), 2):
        f = combine((1, 1, -1, -2, -1), (t[i], t[j], a, b, p))
        need(grade(f, chain) == (0, 0, 0, 1), "five")
        need(grade(f, cols) == add(deg[i], deg[j]), "exterior square")
        charged.extend(root_orbit(f, chain))
    need(len(gauge) == len(internal) == 20 and len(charged) == 100, "branching")
    need(gauge | internal | set(charged) | set(map(neg, charged)) == ID.keys(), "root identity")

    neutral = [r for r in ROOTS if not any(grade(r, cols))]
    neutral_y = [r for r in neutral if dot(r, z) == 0]
    need(len(neutral) == (22 if extra else 40), "visible roots")
    need(len(neutral_y) == (10 if extra else 8), "roots centralizing Y")
    if extra:
        (i, j), = [(i,j) for i,j in combinations(range(5), 2) if deg[i] == deg[j]]
        x = diff(t[i], t[j])
        other = [r for r in ROOTS if grade(r,(a,b,x,z)) == (1,0,1,1)]
        need(len(other) == 2 and all(grade(r, cols) == deg[i] for r in other),
             "internal weak label")
        need(all(not any(map(sum, cohom(grade(r, cols)))) for r in other), "wrong weak")
    else:
        i, = [i for i,d in enumerate(deg) if not any(d)]
        j = -1
        x = diff(tuple(5*u for u in t[i]), combine((1,)*5, t))
    need(dot(x, x) == (2 if extra else 20) and not any(grade(x, chain+cols+(z,))),
         "extra Abelian direction")
    # Choose the second holonomy with a compensating sign on an ordinary ten.
    h = next(m for m in range(5) if m not in (i,j) and cohom(deg[m])[1] == (0,)*4)
    twist = diff(t[i], t[h])
    need(twist in ID and not any(grade(twist, chain+(z,))), "witness")
    return deg, i, j, h, w, twist, x


def ambient(d):
    if -1 in d:
        return None, (0,)*4
    q = sum(u < 0 for u in d)
    m = [u if u >= 0 else -u-2 for u in d]
    dimension = prod(u+1 for u in m)
    tr_d = tr_j = (-1)**q if all(u%2 == 0 for u in m) else 0
    tr_dj = (-1)**(sum(m)//2) if tr_d else 0
    traces = (dimension, tr_d, tr_j, tr_dj)
    values = tuple(sum(tr * (-1)**((ch & g).bit_count()) for g,tr in enumerate(traces))
                   for ch in range(4))
    need(sum(d)%2 == 0 and all(v >= 0 and v%4 == 0 for v in values), "characters")
    return q, tuple(v//4 for v in values)


@lru_cache(None)
def cohom(d):
    q, vect = ambient(d)
    r, bdry = ambient(tuple(n-2 for n in d))
    need(q != r or q is None, "polynomial rank would matter")
    one, two = (tuple((a if q == j else 0) + (b if r == j+1 else 0)
                      for a,b in zip(vect,bdry)) for j in (1,2))
    chi = prod(u+1 for u in d) - prod(u-1 for u in d)
    need(all(4*(b-a) == chi for a,b in zip(one,two)), "index")
    return one, two


def bundles(deg):
    for size in (1,2):
        for ids in combinations(range(5),size):
            d = tuple(sum(deg[i][j] for i in ids) for j in range(4))
            one, two = cohom(d)
            need(cohom(neg(d)) == (two,one), "Serre")
            yield ids, d, one, two


def assignments():
    return [x+(x[0]^x[1]^x[2]^x[3],) for x in product(range(4),repeat=4)]


SIGNS = assignments()


@lru_cache(None)
def classify(extra):
    # All assignments at fixed Y up to its connected flux centralizer.
    gauge_orbits = {(tuple(sorted(s[:3])),tuple(sorted(s[3:]))) for s in SIGNS}
    inner = {tuple(sorted(s[:2]))+s[2:] if extra else s for s in SIGNS}
    need(len(gauge_orbits) == 50 and len(inner) == (160 if extra else 256),
         "Weyl orbits")
    other = 0
    if extra:
        # For a distinct internal weak factor take the equal-degree pair first.
        for c, d, e, u, v in SIGNS:
            if c == d == e and u != v and c not in (u,v):
                other += sum(s[0] == s[1] for s in SIGNS)
    need(other == (384 if extra else 0), "alternative count")
    # For each simple block count positive roots and unordered nonorthogonal
    # pairs of distinct positive roots, additive for products.
    kinds = Counter()
    for s in SIGNS:
        counts = [s.count(i) for i in range(4)]
        for beta in range(4):
            if extra:
                blocks = [(n*(n-1)//2, n) for n in counts]
                if beta == 0:
                    blocks.append((1,2))
            elif beta == 0:
                blocks = [(n*(n-1), 2*n-2) for n in counts]
            else:
                unions = [counts[c]+counts[c^beta] for c in range(4) if c < (c^beta)]
                blocks = [(n*(n-1)//2, n) for n in unions]
            total = sum(n for n,h in blocks)
            edges = sum(n*(h-2) for n,h in blocks)
            kinds[total,edges] += 64
    need(sum(kinds.values()) == 65536, "all torus actions")
    return len(gauge_orbits)*len(inner),other,kinds


def spectrum(lines,eta,chi):
    # Ordered Q, u^c, e^c, d^c, L. Sum H1 and H2 separately.
    out = [[0,0] for _ in range(5)]
    for ids, d, one, two in lines:
        if len(ids) == 1:
            c = chi[ids[0]]
            target = ((0,c^eta),(1,c),(2,c))
        else:
            i,j = ids
            c = chi[i]^chi[j]
            target = ((3,c),(4,c^eta))
        for pos,tw in target:
            out[pos][0] += one[tw]
            out[pos][1] += two[tw]
    need(all(a-b == 3 for a,b in out), "three net families")
    return tuple(b for a,b in out)


def algebra(eta,break_char,extra):
    if not eta:
        return int(bool(break_char))
    if not break_char:
        return 2
    return 3 if extra or eta == break_char else 4


def key(spec):
    need(all(0 <= n < 8 for n in spec), "spectrum encoding")
    return sum(n*(8**j) for j,n in enumerate(spec))


def record(kind, *fields):
    return "U4V "+kind+" "+" ".join(map(str,fields))+" ."


def calculate(batch):
    rows,table = [],[]
    head = ("row","k","ordinal","case","class","d_root","j_root",
            "Q_pairs","uc_pairs","ec_pairs","dc_pairs","L_pairs")
    table.append("\t".join(head + tuple("2X"+str(i) for i in range(1,9))))
    kinds = Counter()
    placement_types = {}
    for item in batch:
        row,k,n,case,extra = item[:5]
        deg, i, j, h, w, twist, x = unpack(item)
        lines = list(bundles(deg))
        exc = [p for p,u in enumerate(deg) if any(cohom(u)[1])]
        kind = 2 if extra else int(not exc)
        need(len(exc) == int(kind == 0), "exceptional ten")
        need(placement_types.setdefault(n,kind) == kind, "common class")
        kinds[kind] += 1
        classes,other,kinds_all = classify(extra)
        rows.append(record("basis",row,k,n,case,kind,40-18*extra,8+2*extra,classes,other))
        rows.append(record("structure",row,*(i for (q,e),f in sorted(kinds_all.items())
                                             for i in (q,e,f))))
        for ids,d,one,two in lines:
            code = sum(1 << p for p in ids)
            rows.append(record("line",row,code,*d,*one,*two))

        groups = [0]*5
        hist = Counter()
        faithful = 0
        for eta in range(4):
            for chi in SIGNS:
                beta = chi[i]^chi[j] if extra else chi[i]
                g = algebra(eta,beta,extra)
                groups[g] += 1
                if g != 4-extra:
                    continue
                faithful += len(set(chi+(eta,))-{0}) >= 2
                out = spectrum(lines,eta,chi)
                # Independent reduced formulas in the report.
                if kind == 0:
                    c = chi[exc[0]]
                    formula = (int(c!=eta),int(c!=0),int(c!=0),3+(c!=beta),3+(c!=(beta^eta)))
                elif kind == 1:
                    formula = (0,0,0,3,3)
                else:
                    formula = (0,0,0,4,3+(beta!=eta))
                need(out == formula, "pair count formula")
                hist[key(out)] += 1
        need(groups == ([64,192,192,576,0] if extra else [64,192,192,192,384]), "gauge")
        need(faithful == (552 if extra else 384), "faithful")
        rows.append(record("gauge",row,*groups,faithful))
        for num,freq in sorted(hist.items()):
            rows.append(record("pairs",row,num,freq))

        # Explicit injective Wilson pair, given by two doubled roots in E8.
        chosen = tuple(2 if r in (i,h) else 0 for r in range(5))
        example = spectrum(lines,1,chosen)
        rows.append(record("witness",row,ID[w],ID[twist],*example))
        table.append("\t".join(map(str,(row,k,n,case,"ABC"[kind],ID[w],ID[twist],*example,*x))))
    need(kinds == {0:24,1:8,2:4}, "assignments")
    need(Counter(placement_types.values()) == {0:6,1:2,2:4}, "placements")
    return rows+["U4V fail 0"], "\n".join(table)+"\n"


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"U4V ")]


def check(receipt, data, reference, source):
    need(all(receipt[k] == v for k, v in PINS.items()), "configuration")
    need(receipt["application"] == APP and receipt["qemu_reaped"] is True, "run")
    need(receipt["source"] == source and receipt["serial"] == digest(data), "digest")
    text = data.decode(errors="replace")
    need("UEFI v" in text and "display: Bochs, 1920x1080" in text, "boot")
    need(receipt["kernel"]+" (measured; equal" in text, "kernel")
    starts = re.findall(r"starting Research \(\d+ bytes, SHA-256 ([0-9a-f]{64})\)", text)
    need(starts == [receipt["elf"]], "ELF")
    need(text.count("Research ended") == 1 and "Research ended DONE: exit 0 " in text
         and "ended FAULT" not in text and "KERNEL STOPPED:" not in text, "exit")
    rows = payload(data)
    need(rows == receipt["payload"] and len(rows) == len(reference), "payload")
    need(rows == reference, "gauge or spectrum")


def changes(rows, elf):
    for row in rows[:-1]:
        fields = row.split()
        first = 2
        for i in range(first, len(fields)-1):
            edited = fields.copy()
            edited[i] = str(int(edited[i])+1)
            yield row, " ".join(edited)
    yield "U4V fail 0", "U4V fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    parser = ArgumentParser()
    parser.add_argument("--input-dir", type=Path, default=HERE.parent / "U4R")
    args = parser.parse_args()
    batch = models(args.input_dir)
    rows, table = calculate(batch)
    source = (HERE / (APP + ".c")).read_bytes()
    need(packed(batch) in source.decode("ascii").replace("\r\n","\n"), "guest inputs")
    need(table == (HERE / "Wilson.tsv").read_text(encoding="ascii"), "witness table")
    need(len(rows) == 797, "record count")
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest(source)
    check(receipt, data, rows, source)
    rejected = 0
    for old, new in changes(rows, receipt["elf"]):
        need(old != new and data.count(old.encode()) == 1, "mutation")
        altered = data.replace(old.encode(), new.encode(), 1)
        edited = dict(receipt, serial=digest(altered), payload=payload(altered))
        try:
            check(edited, altered, rows, source)
        except RuntimeError:
            rejected += 1
        else:
            raise RuntimeError("mutation accepted")
    print(f"PASS U4V | {len(rows)} records | 12 placements | 36 assignments | "
          f"14,592 marked minimal non-Abelian actions | {rejected} mutations rejected")


if __name__ == "__main__":
    main()
