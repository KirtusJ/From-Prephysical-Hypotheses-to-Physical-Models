"""Q17.F. Run python -IBO -X utf8 verify.py with python-flint 0.9.0."""
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path

from flint import acb, acb_mat, arb, ctx

ctx.prec = 256
ROOT = Path(__file__).resolve().parent
APP = "Q17F_Clocks"
N = (0, 623, 638, 654, 705, 918, 994, 1157, 1172, 1185, 1200, 1308)
A = (34375, 20010, 7952, 19446, 16788, 15171, 17814, 23563, 13239, 37817, 69208, 14033)
B = (24316, 24611, 22689, 25496, 24051, 26046, 30202, 29377, 32999, 35520, 36255, 30679)
# From the review: i, nearest 10^-12 bias, floor in 10^-3 percent, nearest 10^-8 nats.
SUMMARY = [(2253, 181531219855, 59051, 183809449),
           (16,   190000075659, 59475, 177339820),
           (3092, 258388624473, 62894, 243646070)]
# New bounds: lower bias in units of 10^-12, upper witness time in units of 10^-7.
BRACKETS = [(181527154008, 1407965136),
            (189985316535, 2479041463),
            (258374866075, 249058068)]


def need(ok, why):
    if not ok:
        raise ValueError(why)


def nearest(x, scale):
    y = (scale*x + arb(1)/2).floor().unique_fmpz()
    need(y is not None, "unresolved rounding")
    return int(y)


def phase(z):
    return acb(z).exp_pi_i()


def entropy(ps):
    return -sum(p*p.log() for p in ps)


def unit(x):
    norm = arb(sum(v*v for v in x)).sqrt()
    return [v/norm for v in x]


def entry(d):
    # Square-wave integral against exp(i*d*phi) / (2*pi).
    return acb(0, (1-(-1)**abs(d))/(arb.pi()*d)) if d else acb(0)


EFFECT = acb_mat([[entry(k-j) for k in range(12)] for j in range(12)])
TILT = [phase(arb(j)/16)/arb(12).sqrt() for j in range(12)]
VECTORS = (TILT, [z.conjugate() for z in TILT], unit(A), unit(B))
W = 1308*arb.pi()/4096


def costs():
    # Two-state mixture has the nonzero spectrum of its weighted Gram matrix.
    overlap = abs(sum(z*z for z in TILT))
    mix = arb(12).log() - entropy(((1+overlap)/2, (1-overlap)/2))
    return [mix] + [entropy([x*x for x in v]) for v in VECTORS[2:]]


def readings(t):
    u = [phase(-n*t/4096) for n in N]
    states = acb_mat([[v[j]*u[j] for v in VECTORS] for j in range(12)])
    b = states.conjugate().transpose() * EFFECT * states
    need(all(0 in b[j, j].imag for j in range(4)), "non-real expectation")
    return [(b[0, 0].real + b[1, 1].real)/2, b[2, 2].real, b[3, 3].real]


def continuous(col, samples):
    lo, t = BRACKETS[col]
    lower = arb(lo)/10**12
    need(readings(arb(t)/10**7)[col] < arb(lo+1)/10**12, ("upper", col))
    # Certify the lower endpoint on the full union of closed cells.
    work = [(arb(i+16)/16, arb(1)/16, a, b, 0)
            for i, (a, b) in enumerate(zip(samples, samples[1:]))]
    splits = 0
    while work:
        t0, h, a, b, depth = work.pop()
        threshold = lower + (W*h)**2/8
        if a > threshold and b > threshold:
            continue
        need(depth < 25 and a > lower and b > lower, ("lower", col, t0))
        m = readings(t0+h/2)[col]
        work.extend([(t0, h/2, a, m, depth+1), (t0+h/2, h/2, m, b, depth+1)])
        splits += 1
    return splits


def analytic_constants():
    # r = stopping denominator, alpha = Young parameter on the fine distance.
    for r, alpha, overlap, result in [(12, 1, 5, 45), (64, 3, F(13, 3), F(6656, 441))]:
        gamma = F(1, 4)-F(1+alpha, 2*r)
        s = 1/(24*gamma)
        loss = 1/(48*s)
        need(loss/(2*(gamma-loss)) == F(1, 2), "boundary")
        need(3*s*(1+F(1, alpha))*overlap/(2*(gamma-loss)) == result, "constant")
    need(4 + F(64, 4**4)/(1-F(1, 4)) == F(13, 3), "overlap")
    need(nearest(1-entropy([arb(1)/4, arb(3)/4])/arb(2).log(), 10**5) == 18872,
         "serial encoding exponent")


def check_row(line, expected):
    need(line == expected, ("guest mismatch", line, expected))


def check_guest(grid):
    log = ROOT/"logs"
    raw = (log/(APP+".serial")).read_bytes()
    record = json.loads((log/(APP+".json")).read_bytes())
    need(record["application"] == APP and record["qemu_reaped"] is True, "guest")
    need(record["source"] == sha256((ROOT/(APP+".c")).read_bytes()).hexdigest(), "source")
    need(record["serial"] == sha256(raw).hexdigest(), "serial")
    pins = dict(loader="835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
                disk="3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
                kernel="52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
                elf="bba07d277756c489640f3787853b0f63b212aedee6592cd1041dafc9479052db")
    need(all(record[k] == v for k, v in pins.items()), "receipt")
    serial = raw.decode()
    need(record["kernel"]+" (measured; equal" in serial, "kernel")
    need("starting Research (8880 bytes, SHA-256 "+record["elf"]+")" in serial, "ELF")
    need(serial.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in serial and "KERNEL STOPPED:" not in serial, "exit")
    rows = [line for line in serial.splitlines() if line.startswith("Q17F ")]
    need(record["payload"] == rows and len(rows) == len(grid)+1 and
         rows[-1] == "Q17F fail 0", "payload")
    rejected = 0
    for i, row in enumerate(grid, 16):
        expected = "Q17F " + " ".join(map(str, [i]+[nearest(x, 10**8) for x in row]))
        line = rows[i-16]
        check_row(line, expected)
        for j in range(1, 5):
            fields = line.split()
            fields[j] = str(int(fields[j])+1)
            try:
                check_row(" ".join(fields), expected)
            except ValueError:
                rejected += 1
            else:
                raise ValueError(("mutation accepted", i, j))
    print(f"Matched {len(grid)*3} guest biases. Rejected {rejected} one-unit field changes.")


def main():
    analytic_constants()
    penalty = W**2/2048
    need(penalty < arb("0.000491435"), "interpolation")
    grid = [readings(arb(i)/16) for i in range(16, 4097)]
    cost = costs()
    for col, (idx, bias, floor, nats) in enumerate(SUMMARY):
        samples = [row[col] for row in grid]
        x = samples[idx-16]
        for i, v in enumerate(samples, 16):
            need(i == idx or x < v, ("nonunique grid minimum", col, i))
        need(nearest(x, 10**12) == bias, ("bias", col))
        need(nearest(cost[col], 10**8) == nats, ("cost", col))
        p = (1+x-penalty)*50000
        need(floor < p < floor+1, ("success", col))
        splits = continuous(col, samples)
        print(("Mix", "A", "B")[col], idx, x.str(16), "nats", cost[col].str(16),
              "lower success %", floor/1000, "splits", splits, "min * 1e12 in",
              (BRACKETS[col][0], BRACKETS[col][0]+1))
    need(grid[0][1]-penalty > arb("0.18950") > grid[2253-16][0]
         and cost[1] < cost[0] < cost[2], "dominance")
    check_guest(grid)


if __name__ == "__main__":
    main()
