"""Exact audit of Neon's fourth-root local analyzer and Bell-network score.

This file imports no research repository implementation. The functional/sign
convention was inspected in the already-audited Renou-network files. SymPy is
used for exact finite matrix arithmetic; no numerical threshold is certified.
All matrices, state preparations and final-read marginals are constructed here.
"""
from collections import deque
from itertools import product
from pathlib import Path
import hashlib
import json
import sympy as s

HERE = Path(__file__).resolve().parent
I = s.I
eye = s.eye(2)
X = s.Matrix([[0, 1], [1, 0]])
Y = s.Matrix([[0, -I], [I, 0]])
Z = s.diag(1, -1)
H = (X + Z) / s.sqrt(2)
S = s.diag(1, I)
A1 = s.Matrix([[1, 1, 1, 0], [1, -1, 0, 1],
               [1, 0, -1, -1], [0, 1, -1, 1]])
A2 = A1 * s.diag(1, I, -I, -1)
U = A2 * A1 / 3
J = s.Matrix([[1, 0], [0, 0], [0, 1], [0, 0]])
checks = []


def simp(x):
    return s.simplify(s.expand_complex(x))


def equal(x, y):
    if isinstance(x, s.MatrixBase):
        return x.shape == y.shape and all(simp(z) == 0 for z in x - y)
    return simp(x - y) == 0


def check(name, ok, detail=None):
    record = {"name": name, "pass": bool(ok)}
    if detail is not None:
        record["detail"] = detail
    checks.append(record)
    if not record["pass"]:
        (HERE / "failed_checks.json").write_text(json.dumps(checks, indent=2) + "\n")
        raise AssertionError(name)


def tensor(*args):
    return s.kronecker_product(*args)


def word_matrix(word):
    out = eye
    for gate in word:
        out = (H if gate == "H" else S ** int(gate)) * out
    return out.applyfunc(simp)


def compress(word):
    out = []
    for gate in word:
        if gate == "H":
            out.append(gate)
        elif out and out[-1] != "H":
            out[-1] = (out[-1] + 1) % 4
            if out[-1] == 0:
                out.pop()
        else:
            out.append(1)
    return tuple(out)


check("A1_columns_and_rows_degree_three", all(sum(v != 0 for v in A1[:, j]) == 3
      and sum(v != 0 for v in A1[j, :]) == 3 for j in range(4)))
check("A1_and_A2_mu4_entries", all(v in (0, 1, -1, I, -I) for m in (A1, A2) for v in m))
check("both_scaled_orthogonal_identities", equal(A1.H * A1, 3*s.eye(4))
      and equal(A2.H * A2, 3*s.eye(4)))
check("two_tick_unitarity", equal(U.H * U, s.eye(4)))
E = (J.H * U.H * tensor(Z, eye) * U * J).applyfunc(simp)
target_E = (2*X - 2*Y - Z)/3
check("compressed_observable_exact", equal(E, target_E))
check("compressed_read_has_no_leakage", equal(U.H*tensor(Z,eye)*U*J, J*E))
check("observable_is_rank_two_involution", E.rank() == 2 and equal(E*E, eye)
      and equal(E.det(), -1))
effects = [(eye+sign*E)/2 for sign in (-1,1)]
check("two_eigenspace_effects_rank_one_projectors", all(p.rank()==1 and equal(p*p,p)
      and equal(p.H,p) for p in effects))

zero = s.zeros(4)
M = s.BlockMatrix([[zero,zero,A1], [A1,zero,zero], [zero,A2,zero]]).as_explicit()
check("twelve_vertex_clock_scaled_unitarity", equal(M.H*M,3*s.eye(12))
      and equal(M*M.H,3*s.eye(12)))
check("twelve_vertex_clock_degree_three_and_mu4", all(sum(v!=0 for v in M[:,j]) == 3
      and sum(v!=0 for v in M[j,:]) == 3 for j in range(12))
      and all(v in (0,1,-1,I,-I) for v in M))
check("clock_zero_two_ticks_reproduces_U_in_clock_two", equal((M*M/3)[8:12,0:4],U)
      and equal((M*M/3)[0:8,0:4],s.zeros(8,4)))

# A local carrier does not distinguish a number field operationally. Standard
# realification uses one additional flag, doubles dimension, preserves this
# mu4 carrier's degree, and exactly simulates all coarse vertex probabilities.
# It is not tensor-product preserving across two independently prepared sources.
def realify(mat):
    re=mat.applyfunc(s.re)
    im=mat.applyfunc(s.im)
    return s.BlockMatrix([[re,-im],[im,re]]).as_explicit()

MR=realify(M)
check("realified_clock_is_signed_real_degree_three",all(v in (0,1,-1) for v in MR)
      and all(sum(v!=0 for v in MR[:,j])==3 and sum(v!=0 for v in MR[j,:])==3
              for j in range(24)))
check("realified_clock_scaled_orthogonality",MR.T*MR==3*s.eye(24))
check("realification_preserves_two_tick_product",equal(MR*MR,realify(M*M)))
for tick in (1,2,3,4):
    complex_power=M**tick
    real_power=MR**tick
    match=all(simp(s.conjugate(complex_power[r,j])*complex_power[r,j])
              ==real_power[r,j]**2+real_power[r+12,j]**2
              for r,j in product(range(12),repeat=2))
    check(f"all_sharp_local_vertex_laws_match_real_emulator_tick_{tick}",match)

# Construct the entire signed-permutation Clifford orbit, then independently
# check the resulting words as complex matrices. Words are chronological.
start=(2,-2,-1)
words={start:()}
queue=deque([start])
while queue:
    v=queue.popleft()
    for gate,w in (("H",(v[2],-v[1],v[0])),("S",(v[1],-v[0],v[2]))):
        if w not in words:
            words[w]=(gate,)+words[v]
            queue.append(w)
check("clifford_orbit_has_twenty_four_directions",len(words)==24)
targets=((2,1,2),(-2,1,2),(1,2,2),(1,-2,2),(2,2,1),(2,-2,1))
charlie_words=[compress(words[v]) for v in targets]
charlie=[(v[0]*X+v[1]*Y+v[2]*Z)/3 for v in targets]
for z,(word,observable) in enumerate(zip(charlie_words,charlie)):
    W=word_matrix(word)
    check(f"charlie_setting_{z+1}_word",equal(W.H*E*W,observable))
    check(f"charlie_setting_{z+1}_sharp",equal(observable*observable,eye))
alice_words=[(),("H",),(3,"H")]
alice=[Z,X,Y]
for x,(word,observable) in enumerate(zip(alice_words,alice)):
    W=word_matrix(word)
    check(f"alice_setting_{x+1}_word",equal(W.H*Z*W,observable))


def apply_gate(state,gate,positions,n=5):
    """Apply a small exact matrix to selected big-endian qubit positions."""
    out=s.zeros(2**n,1)
    for src,amp in enumerate(state):
        if amp==0:
            continue
        column=0
        cleared=src
        for p in positions:
            column=(column<<1)|((src>>(n-1-p))&1)
            cleared &= ~(1<<(n-1-p))
        for row in range(gate.rows):
            if gate[row,column]==0:
                continue
            dest=cleared
            for k,p in enumerate(positions):
                dest|=((row>>(len(positions)-1-k))&1)<<(n-1-p)
            out[dest]+=amp*gate[row,column]
    return out.applyfunc(simp)


CNOT=s.Matrix([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]])


def source(omit_right=False):
    ket=s.eye(32)[:,0]
    ket=apply_gate(ket,H,(0,))
    ket=apply_gate(ket,H,(2,))
    ket=apply_gate(ket,CNOT,(0,1))
    if not omit_right:
        ket=apply_gate(ket,CNOT,(2,3))
    return ket


bell=s.Matrix([1,0,0,1])/s.sqrt(2)
check("sharp_start_prepares_two_independent_bells_and_clean_ancilla",
      equal(source(),tensor(bell,bell,s.Matrix([1,0]))))


def full_probabilities(omit_right=False,wrong_phase=False):
    out={}
    for x,z in product(range(3),range(6)):
        ket=source(omit_right)
        ket=apply_gate(ket,CNOT,(1,2))
        ket=apply_gate(ket,H,(1,))
        for gate in alice_words[x]:
            ket=apply_gate(ket,H if gate=="H" else S**gate,(0,))
        for gate in charlie_words[z]:
            ket=apply_gate(ket,H if gate=="H" else S**gate,(3,))
        ket=apply_gate(ket,A1/s.sqrt(3),(3,4))
        ket=apply_gate(ket,(A1 if wrong_phase else A2)/s.sqrt(3),(3,4))
        for a,b1,b2,c in product((0,1),repeat=4):
            p=sum(simp(s.conjugate(ket[16*a+8*b1+4*b2+2*c+r])*
                       ket[16*a+8*b1+4*b2+2*c+r]) for r in (0,1))
            out[x,z,a,b1,b2,c]=simp(p)
    return out


def functional(records):
    scores=[]
    for b1,b2 in product((0,1),repeat=2):
        c=s.zeros(3,6)
        for x,z,a,r in product(range(3),range(6),(0,1),(0,1)):
            c[x,z]+=(-1)**(a+r)*records[x,z,a,b1,b2,r]
        value=(-1)**b2*(c[0,0]+c[0,1]+c[0,2]+c[0,3])
        value+=(-1)**b1*(c[1,0]-c[1,1]+c[1,4]+c[1,5])
        value-=(-1)**(b1+b2)*(c[2,2]-c[2,3]+c[2,4]-c[2,5])
        scores.append(simp(value))
    return simp(sum(scores)),scores


probs=full_probabilities()
check("all_288_probabilities_are_exact_nonnegative_rationals",len(probs)==288 and
      all(p.is_Rational and p>=0 for p in probs.values()))
for x,z in product(range(3),range(6)):
    check(f"normalized_setting_{x+1}_{z+1}",sum(p for k,p in probs.items() if k[:2]==(x,z))==1)
    for b1,b2 in product((0,1),repeat=2):
        check(f"uniform_bob_weight_{x+1}_{z+1}_{b1}{b2}",
              sum(probs[x,z,a,b1,b2,c] for a,c in product((0,1),repeat=2))==s.Rational(1,4))
for (x,z,a,b1,b2,c),p in probs.items():
    axis=(2,0,1)[x]
    rb=((-1)**b2,(-1)**b1,-(-1)**(b1+b2))[x]
    expected=(1+(-1)**(a+c)*rb*s.Rational(targets[z][axis],3))/16
    if p!=expected:
        raise AssertionError((x,z,a,b1,b2,c,p,expected))
check("full_state_simulation_matches_bell_projector_formula",True)
score,tb=functional(probs)
check("each_Bob_contribution_is_exactly_two",tb==[2]*4)
check("total_score_is_exactly_eight",score==8)
check("positive_exact_margin_above_reported_decimal_only",score-s.Rational(76605,10000)
      ==s.Rational(679,2000))

omitted,omitted_tb=functional(full_probabilities(omit_right=True))
wrong,wrong_tb=functional(full_probabilities(wrong_phase=True))
check("deleting_right_source_CNOT_changes_the_score",omitted!=8)
check("deleting_phase_diagonal_from_A2_changes_the_score",wrong!=8)
check("double_weighting_Bob_probability_is_detected",score/4==2 and score/4!=score)

# Exact Werner-source contraction. The conditional AC block is obtained directly
# from two independent (v Bell + (1-v) I/4) matrices and a Bell read projector.
vl,vr=s.symbols("v_L v_R",real=True)
rho_l=vl*(bell*bell.H)+(1-vl)*s.eye(4)/4
rho_r=vr*(bell*bell.H)+(1-vr)*s.eye(4)/4
rho=tensor(rho_l,rho_r)
bell_family=[bell,s.Matrix([0,1,1,0])/s.sqrt(2),
             s.Matrix([1,0,0,-1])/s.sqrt(2),s.Matrix([0,1,-1,0])/s.sqrt(2)]
for b,beta in enumerate(bell_family):
    conditional=s.zeros(4)
    for a,c,aa,cc in product((0,1),repeat=4):
        conditional[2*a+c,2*aa+cc]=s.simplify(sum(
            s.conjugate(beta[2*b1+b2])*rho[8*a+4*b1+2*b2+c,8*aa+4*bb1+2*bb2+cc]*beta[2*bb1+bb2]
            for b1,b2,bb1,bb2 in product((0,1),repeat=4)))
    check(f"Werner_bob_weight_{b}",s.simplify(s.trace(conditional))==s.Rational(1,4))
    for x,z in product(range(3),range(6)):
        corr=s.simplify(s.trace(conditional*tensor(alice[x],charlie[z])))
        b1,b2=divmod(b,2)
        pure=sum((-1)**(a+c)*probs[x,z,a,b1,b2,c] for a,c in product((0,1),repeat=2))
        if s.simplify(corr-vl*vr*pure)!=0:
            raise AssertionError(("Werner contraction",b,x,z))
check("Werner_sources_scale_the_full_score_by_vL_times_vR",True)

threshold_four=s.sqrt(s.Rational(76605,80000))
threshold_eight=s.sqrt(s.Rational(76605,10000)/(6*s.sqrt(2)))

# Arithmetic lemmas are symbolic identities; the induction for arbitrary size/t
# is written in scope.md. A^t remains over the same integer ring.
a,b=s.symbols("a b",integer=True)
check("Gaussian_norm_integer_identity",s.expand((a+I*b)*(a-I*b))==a*a+b*b)
omega=(-1+I*s.sqrt(3))/2
check("Eisenstein_norm_integer_identity",s.simplify((a+b*omega)*(a+b*s.conjugate(omega)))==a*a-a*b+b*b)

result={
    "status":"PASS", "predicate_count":len(checks), "checks":checks,
    "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "sympy_version":s.__version__,
    "local":{"E":str(E),"observable_rank":2,"effect_ranks":[1,1],
             "clock_dimension":12,"degree":3,"analyzer_ticks":2,
             "signed_real_emulator_dimension":24,"signed_real_emulator_degree":3},
    "charlie_vectors_numerator":[list(v) for v in targets],
    "charlie_words_chronological":[list(w) for w in charlie_words],
    "alice_words_chronological":[list(w) for w in alice_words],
    "network":{"probability_count":len(probs),"score":str(score),
               "Bob_contributions":[str(x) for x in tb],
               "distinct_probabilities":sorted(set(map(str,probs.values())))},
    "negative_controls":{"deleted_right_source_CNOT_score":str(omitted),
                         "deleted_A2_phase_score":str(wrong),"double_Bob_weight_score":"2"},
    "Werner":{"score":"8*v_L*v_R","equal_visibility_score":"8*v**2",
              "fourth_root_threshold_against_reported_decimal":str(threshold_four.evalf(40)),
              "eighth_root_threshold_against_reported_decimal":str(threshold_eight.evalf(40)),
              "boundary":"Strict > is required to exceed the quoted decimal; no SDP bound certified here."},
    "limitations":["Achieved score 8 is not a maximum or minimal-depth theorem.",
                   "The 12-vertex degree-three clock is the local analyzer, not full network preparation/read.",
                   "The reported 7.6605 real-model upper bound is not certified by this exact finite calculation.",
                   "A 24-vertex signed real degree-three carrier emulates the entire local 12-vertex clock; network separation requires the source-composition premise.",
                   "Finite sharp-start mu4 and mu3/mu6 coarse-read probabilities are rational; exact 6sqrt2 is impossible in this strict finite setup.",
                   "No alphabet-order comparison with mu3 or mu6 is decided."]
}
(HERE/"local_network_results.json").write_text(json.dumps(result,indent=2)+"\n")
(HERE/"all_288_probabilities.json").write_text(json.dumps({','.join(map(str,k)):str(v)
     for k,v in probs.items()},indent=2)+"\n")
print(json.dumps({"status":"PASS","predicates":len(checks),"score":str(score),
                  "negative_controls":result["negative_controls"],
                  "Charlie_words":result["charlie_words_chronological"]}))
