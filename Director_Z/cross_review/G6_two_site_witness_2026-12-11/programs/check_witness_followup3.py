r"""check_witness_followup3.py OUT -- Director Z6, 11 December 2026.
Follow-up to check_witness_followup2.py after an outside audit (Gemini, relayed by the principal the same day)
stated the limit of the two-copy score in temperature. It tests one sentence of THIS side's record, which said the
score is bought "at the price of nearly all of the temperature range", and two sentences of the audit.

Setting: t = tanh(beta J); one copy rho_B(t) is entangled iff t > sqrt(2) - 1 (V2 of followup);
W(t) = t^4 - 4t^2 + 12t - 5 for two independent copies (V1), positive iff t > t* (V3').
Temperature T = 1/beta in units of J: T(t) = 1/atanh(t), decreasing in t.

Predicates, fixed before the first run. Decisions are made on rigorous interval enclosures (mpmath iv, 40 digits):
a predicate passes only if the whole enclosure lies inside the stated bracket.
 U1  t* lies in (0.49266, 0.49267): sign of W at the two rational endpoints (exact rationals).
 U2  fraction of the entangled temperature range (0, T_ent) on which the score is positive,
     T(t*)/T(sqrt2-1), lies in (0.8166, 0.8169). [So the score MISSES between 18.3 and 18.4 per cent of that range.]
 U3  the same fraction measured in t, (1 - t*)/(1 - (sqrt2-1)), lies in (0.8660, 0.8662).
 U4  the relative rise in temperature from the working point t = 1/2 to the threshold, T(t*)/T(1/2) - 1,
     lies in (0.0180, 0.0181).
 U5  this side's recorded sentence "nearly all of the temperature range" is FALSE as a description of U2
     (passes iff the missed fraction's enclosure is below 0.5).
 U6  the audit's heading "witness misses 81.7% of the entangled temperature range" is inverted
     (passes iff the detected fraction's enclosure rounds to 0.817 and the missed one to 0.183).
"""
import sys, os, json
from fractions import Fraction as Fr
from mpmath import iv
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
iv.dps = 40
W = lambda t: t**4 - 4*t**2 + 12*t - 5
lo, hi = Fr(49266, 100000), Fr(49267, 100000)
R = {}
R['U1'] = {'W(lo)': str(W(lo)), 'W(hi)': str(W(hi)), 'pass': W(lo) < 0 < W(hi)}
# W increasing on (0,1): W' = 4t^3 - 8t + 12 > 12 - 8 > 0 there, so the root is unique in (lo, hi).
ts = iv.mpf(['0.49266', '0.49267'])
te = iv.sqrt(2) - 1
T = lambda t: 2 / iv.log((1 + t) / (1 - t))   # 1/atanh(t); the interval context has no atanh (run1 crashed here)
half = iv.mpf(1) / 2
fT = T(ts) / T(te); ft = (1 - ts) / (1 - te); rise = T(ts) / T(half) - 1
def inside(x, a, b): return bool(x.a > a and x.b < b)
R['U2'] = {'enclosure': [str(fT.a), str(fT.b)], 'pass': inside(fT, 0.8166, 0.8169)}
R['U3'] = {'enclosure': [str(ft.a), str(ft.b)], 'pass': inside(ft, 0.8660, 0.8662)}
R['U4'] = {'enclosure': [str(rise.a), str(rise.b)], 'pass': inside(rise, 0.0180, 0.0181)}
missed = 1 - fT
R['U5'] = {'missed enclosure': [str(missed.a), str(missed.b)], 'pass': bool(missed.b < 0.5)}
R['U6'] = {'detected rounds to': [round(float(fT.a), 3), round(float(fT.b), 3)], 'missed rounds to': [round(float(missed.a), 3), round(float(missed.b), 3)],
           'pass': round(float(fT.a), 3) == round(float(fT.b), 3) == 0.817 and round(float(missed.a), 3) == round(float(missed.b), 3) == 0.183}
R['all'] = all(v['pass'] for v in R.values())
with open(out, 'x') as f: f.write(json.dumps(R, indent=1) + '\n')
print(json.dumps({k: (v['pass'] if isinstance(v, dict) else v) for k, v in R.items()}))
