"""Audit the numerical claims about drift, acceptance, reference sign and shot counts."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import atanh, ceil, log, sqrt
import json


def check():
    d_c_p = [(a + b, a * b, int(a == b == -1)) for a, b in product((1, -1), repeat=2)]
    residuals = []
    for (d, c, p), (e, k, q) in product(d_c_p, repeat=2):
        left = 4*(p+q) - c*k + (d-1)*(e-1)
        assert left == 4*p*(1-k) + 4*(1-c)*q + 16*p*q
        residuals.append(left)
    assert Counter(residuals) == {0: 11, 8: 4, 16: 1}

    def W(t):
        return t**4 - 4*t*t + 12*t - 5

    lo, hi = F(49, 100), F(1, 2)
    for _ in range(70):
        mid = (lo+hi)/2
        if W(mid) > 0:
            hi = mid
        else:
            lo = mid
    assert W(lo) <= 0 < W(hi) and W(F(1, 2)) == F(1, 16)
    T_w = 1/atanh(float(mid))
    T_ent = 1/atanh(sqrt(2)-1)

    qs = (-16, -8, 0, 8, 16)
    vs = [(a-1)*(b-1) for a,b in product(qs,repeat=2)]
    ws = [-(a-1)*(b-1) + 2*(a+b)-4 for a,b in product(qs,repeat=2)]
    assert (min(vs),max(vs),min(ws),max(ws)) == (-255,289,-357,251)

    # At fixed mask character c, balanced hidden detector sign u; raw output u.
    h, eps = F(1,256), F(1,256)
    for c in (-1,1):
        edges = [h*(1+eps*u*c) for u in (-1,1)]
        assert min(edges)>0 and sum(edges)/2==h
        assert sum(u*c*p for u,p in zip((-1,1),edges))/(2*h)==eps
    assert h*eps==F(1,65536)
    # Fréchet bounds for commuting signed bits, checked on the four extremal laws.
    for u,j in product((-1,1),repeat=2):
        assert -1+abs(u+j) <= u*j <= 1-abs(u-j)
    # Signed-reference example: a nonzero observed response can fix the sign
    # even if u+j<=1. A feasible reference has u=j=9/20, k=1/2.
    u=j=F(9,20)
    k=F(1,2)
    weights=[(1+a*u+b*j+a*b*k)/4 for a,b in product((-1,1),repeat=2)]
    assert min(weights)>=0 and sum(weights)==1
    assert u+j-1==-F(1,10) and u+j-1 > -F(1,4) and F(1,2)*k==F(1,4)

    # Illustrative fixed accepted sample sizes, with simultaneous two-sided Hoeffding
    # coverage 95% for 17 raw means. The same far trials supply all eight words.
    near_h = F(1,4096)
    def ratio_radius(c, theta, score_limit):
        far_h = F(score_limit, 10**6)
        return 2*far_h*(1+theta/c)/(1-2*far_h/c)
    e2=ratio_radius(F(1,4),F(1,2),8)
    e4=ratio_radius(F(1,16),F(1,4),64)
    margin=F(1,256)-2*near_h-12*e2-4*e4
    assert margin>0
    # Hoeffding uses the score range, not its maximum absolute value.
    def shots(width,half):
        return ceil(width**2*log(2*17/0.05)/(2*float(half)**2))
    accepted_near=shots(2,near_h)
    accepted_far=shots(128,F(64,10**6))
    assert accepted_far==shots(16,F(8,10**6))
    # Derive variance of the simpler, trusted direct far V read at nominal G x G.
    # q^2 averages to 40 I by summing the ideal one-coin far effects (see note).
    # E(u) = [a I + b X + c Z]/8 at each ordered far offset.
    effects=[(1,-1,0), (3,-1,-2), (3,1,2), (1,1,0)]
    x_score=[-4,0,0,4]
    z_score=[2,-2,2,-2]
    mean_q=second_q=total=F(0)
    for i,j in product(range(4),repeat=2):
        a,b,c=effects[i]
        scale_b,x_b,z_b=effects[j]
        probability=(a*scale_b+F(b*z_b+c*x_b,2))/64
        assert probability>=0
        q=x_score[i]*z_score[j]+z_score[i]*x_score[j]
        total+=probability
        mean_q+=probability*q
        second_q+=probability*q*q
    assert total==mean_q==1
    assert second_q==40
    var_v=int((second_q-2*mean_q+1)**2)
    assert var_v==1521
    return dict(operator_spectrum=dict(Counter(residuals)),witness_root=float(mid),
                retained_temperature_fraction=T_w/T_ent, lost_temperature_fraction=1-T_w/T_ent,
                heating_fraction=T_w*atanh(.5)-1,
                direct_V_range=[min(vs),max(vs)],direct_W_minus_K_range=[min(ws),max(ws)],
                near_drift_only_slack=float(F(1,256)-F(1,1000)),
                per_mask_success=str(h),hidden_conditional_perturbation=str(h*eps),
                false_filtered_signal=str(eps),w2_error=float(e2),w4_error=float(e4),
                finite_data_margin=float(margin),near_accepted=accepted_near,
                far_accepted_each=accepted_far,expected_total_launches=256*(accepted_near+2*accepted_far),
                trusted_direct_V_variance=var_v,
                nominal_one_standard_error_accepted=var_v*1536**2)


if __name__ == "__main__":
    print(json.dumps(check(),indent=2))
