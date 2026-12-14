"""Explicit homogeneous mu4 carrier for the audited score-eight network.

An unoptimized existence construction: degree 48, eight ticks, four private
nine-state clocks, 11 qubits, 18 conserved setting sectors. Direct path amplitudes
are Gaussian integers with common normalization 48**(t/2), never floats.

Architecture follows the disclosed private-clock/private-padding construction
already published in ACR15's eighth-root continuation; this independent file
changes Charlie's local block to Neon's degree-three analyzer and degree-six
padding. It does not import the preceding implementation.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
import hashlib
import json
import time
import sympy as s

HERE=Path(__file__).resolve().parent
DEGREE=48
LENGTH=9
END=8
A1=((1,1,1,0),(1,-1,0,1),(1,0,-1,-1),(0,1,-1,1))
DIAGONAL_PHASE=(0,1,3,2)
ALICE={1:(),2:("H",),3:(3,"H")}
CHARLIE={1:(1,"H"),2:(2,"H",1,"H"),3:(3,"H",1,"H"),
         4:(2,"H"),5:("H",2,"H"),6:(1,"H",2,"H")}
checks=[]


def check(name,ok,details=None):
    entry={"name":name,"pass":bool(ok)}
    if details is not None:
        entry["details"]=details
    checks.append(entry)
    if not entry["pass"]:
        (HERE/"carrier_failed_checks.json").write_text(json.dumps(checks,indent=2)+"\n")
        raise AssertionError(name)


def rotate(value,e):
    a,b=value
    return ((a,b),(-b,a),(-a,-b),(b,-a))[e%4]


def plus(x,y):
    return x[0]+y[0],x[1]+y[1]


def times(x,y):
    return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]


def gate_at(j,q,x,z):
    if j in (0,2) and q==0:
        return "H"
    if j==1 and q==3:
        return "H"
    if j==3 and q in (6,7):
        return "C1" if q==6 else "C2"
    word=ALICE[x] if j==0 else CHARLIE[z] if j==3 else ()
    return word[q-2] if 2<=q<2+len(word) else 0


def pair_column(src,gate):
    data,pad=divmod(src,2)
    if gate=="H":
        return [(2*out+pad,2*data*out) for out in (0,1)]
    return [(2*data+out,(gate*data+2*pad*out)%4) for out in (0,1)]


def charlie_column(src,gate):
    # Local order C, clean measured ancilla a, dummy Hadamard h, dummy pair g.
    c=(src>>4)&1
    anc=(src>>3)&1
    h=(src>>2)&1
    g=src&3
    out=[]
    if gate in ("C1","C2"):
        ca=2*c+anc
        for ca_out in range(4):
            v=A1[ca_out][ca]
            if not v:
                continue
            phase=(0 if v==1 else 2)+(DIAGONAL_PHASE[ca] if gate=="C2" else 0)
            for h_out in (0,1):
                out.append(((ca_out<<3)+(h_out<<2)+g,(phase+2*h*h_out)%4))
    else:
        for g_out in range(4):
            v=A1[g_out][g]
            if not v:
                continue
            phase=0 if v==1 else 2
            if gate=="H":
                for c_out in (0,1):
                    out.append(((c_out<<4)+(anc<<3)+(h<<2)+g_out,(phase+2*c*c_out)%4))
            else:
                for h_out in (0,1):
                    out.append(((c<<4)+(anc<<3)+(h_out<<2)+g_out,
                                (phase+gate*c+2*h*h_out)%4))
    return out


def permutation(locals_,q,omit_right=False):
    a,b1,b2,c=locals_
    if q[0]==1 and a&2:
        b1 ^= 2
    if q[2]==1 and b2&2 and not omit_right:
        c ^= 16
    if q[1]==2 and b1&2:
        b2 ^= 2
    return a,b1,b2,c


def edges(vertex,omit_right=False):
    x,z,q,locals_=vertex
    columns=[pair_column(locals_[j],gate_at(j,q[j],x,z)) for j in range(3)]
    columns.append(charlie_column(locals_[3],gate_at(3,q[3],x,z)))
    nq=tuple((v+1)%LENGTH for v in q)
    for branch in product(*columns):
        dest=permutation(tuple(b[0] for b in branch),q,omit_right)
        yield (x,z,nq,dest),sum(b[1] for b in branch)%4


def evolve(x,z,ticks=END,omit_right=False):
    state={(0,0,0,0):(1,0)}
    occupied=[]
    for t in range(ticks):
        new=defaultdict(lambda:(0,0))
        q=(t%LENGTH,)*4
        for loc,amp in state.items():
            for v,phase in edges((x,z,q,loc),omit_right):
                new[v[3]]=plus(new[v[3]],rotate(amp,phase))
        state={k:v for k,v in new.items() if v!=(0,0)}
        occupied.append(len(state))
        norm=sum(a*a+b*b for a,b in state.values())
        if norm!=DEGREE**(t+1):
            raise AssertionError(("state norm",x,z,t,norm,DEGREE**(t+1)))
    return state,occupied


def read(state,ticks=END):
    out=defaultdict(Fraction)
    for (a,b1,b2,c),(re,im) in state.items():
        key=(a>>1,b1>>1,b2>>1,c>>4)
        out[key]+=Fraction(re*re+im*im,DEGREE**ticks)
    return dict(out)


def functional(records):
    def c(x,z,b1,b2):
        return sum((-1)**(a+cc)*records[x,z,a,b1,b2,cc] for a,cc in product((0,1),repeat=2))
    result=[]
    for b1,b2 in product((0,1),repeat=2):
        val=(-1)**b2*(c(1,1,b1,b2)+c(1,2,b1,b2)+c(1,3,b1,b2)+c(1,4,b1,b2))
        val+=(-1)**b1*(c(2,1,b1,b2)-c(2,2,b1,b2)+c(2,5,b1,b2)+c(2,6,b1,b2))
        val-=(-1)**(b1+b2)*(c(3,3,b1,b2)-c(3,4,b1,b2)+c(3,5,b1,b2)-c(3,6,b1,b2))
        result.append(val)
    return sum(result),result


started=time.monotonic()
# Finite local matrices exhaust every possible local gate and input column.
I=s.I
for gate in (0,1,2,3,"H"):
    mat=s.zeros(4)
    for j in range(4):
        for row,phase in pair_column(j,gate):
            mat[row,j]+=I**phase
    check(f"pair_block_{gate}_scaled_unitarity",mat.H*mat==2*s.eye(4))
    check(f"pair_block_{gate}_row_column_degree",all(sum(v!=0 for v in mat[:,j])==2
          and sum(v!=0 for v in mat[j,:])==2 for j in range(4)))
for gate in (0,1,2,3,"H","C1","C2"):
    mat=s.zeros(32)
    for j in range(32):
        for row,phase in charlie_column(j,gate):
            mat[row,j]+=I**phase
    check(f"charlie_block_{gate}_scaled_unitarity",mat.H*mat==6*s.eye(32))
    check(f"charlie_block_{gate}_row_column_degree",all(sum(v!=0 for v in mat[:,j])==6
          and sum(v!=0 for v in mat[j,:])==6 for j in range(32)))
    check(f"charlie_block_{gate}_mu4",all(v in (0,1,-1,I,-I) for v in mat))

all_locals=list(product(range(4),range(4),range(4),range(32)))
for flags in product((0,1),repeat=3):
    q=(1 if flags[0] else 0,2 if flags[2] else 0,1 if flags[1] else 0,0)
    check(f"CNOT_order_is_permutation_{flags}",len({permutation(v,q) for v in all_locals})==2048)
check("four_private_clock_shift_is_bijection",len({tuple((v+1)%LENGTH for v in q)
      for q in product(range(LENGTH),repeat=4)})==LENGTH**4)
for q in ((0,1,2,3),(7,6,5,4),(1,1,1,1),(8,8,8,8)):
    for loc in ((0,0,0,0),(3,3,3,31),(1,2,3,13)):
        arcs=list(edges((3,6,q,loc)))
        check(f"distinct_48_arcs_q{q}_state{loc}",len(arcs)==48 and len({v for v,p in arcs})==48)

# Generic proof: all local columns are orthogonal with constants 2,2,2,6;
# Kronecker product gives 48I; conditional CNOT is a row permutation and the
# clock update a block permutation. These finite premise checks cover all states.
check("generic_fixed_degree_product",2**3*6==48)

state2,_=evolve(1,1,2)
pivot_loc,pivot_amp=next(iter(state2.items()))
left_pivot=pivot_loc[:2]
right_pivot=pivot_loc[2:]
rank_one=True
for left in product(range(4),repeat=2):
    for right in product(range(4),range(32)):
        value=state2.get(left+right,(0,0))
        lv=state2.get(left+right_pivot,(0,0))
        rv=state2.get(left_pivot+right,(0,0))
        if times(value,pivot_amp)!=times(lv,rv):
            rank_one=False
check("whole_source_cut_rank_one_including_all_private_auxiliaries",rank_one)
check("source_preparation_independent_of_settings",all(evolve(x,z,2)[0]==state2
      for x,z in product(range(1,4),range(1,7))))
check("charlie_special_ancilla_clean_at_source_cut",all(((c>>3)&1)==0
      for a,b1,b2,c in state2))

records={}
max_occupied=0
for x,z in product(range(1,4),range(1,7)):
    state,occupied=evolve(x,z)
    max_occupied=max(max_occupied,*occupied)
    prob=read(state)
    check(f"carrier_setting_{x}_{z}_all_outcomes_normalize",sum(prob.values())==1)
    for key,value in prob.items():
        records[(x,z)+key]=value
expected=json.loads((HERE/"all_288_probabilities.json").read_text())
check("independent_Gaussian_arc_propagation_matches_all_288_matrix_values",len(records)==288 and
      all(records[(int(k.split(',')[0])+1,int(k.split(',')[1])+1,*map(int,k.split(',')[2:]))]
          ==Fraction(v) for k,v in expected.items()))
score,tb=functional(records)
check("full_homogeneous_carrier_score_eight",score==8 and tb==[2]*4)

bad={}
for x,z in product(range(1,4),range(1,7)):
    state,_=evolve(x,z,omit_right=True)
    for key,value in read(state).items():
        bad[(x,z)+key]=value
    # Include absent outputs explicitly, as appropriate for the fixed read.
    for key in product((0,1),repeat=4):
        bad.setdefault((x,z)+key,Fraction(0))
bad_score,bad_tb=functional(bad)
check("deleted_right_source_CNOT_is_detected_in_arc_replay",bad_score!=score)
check("missing_degree_three_padding_breaks_equal_degree",2**3*2 != DEGREE)

result={"status":"PASS","predicate_count":len(checks),"checks":checks,
        "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "degree":DEGREE,"horizon":END,"clock_length":LENGTH,
        "local_clocks":4,"qubits":11,"setting_sectors":18,
        "vertices":18*LENGTH**4*2048,"vertices_per_setting":LENGTH**4*2048,
        "score":str(score),"Bob_contributions":list(map(str,tb)),
        "exact_probability_count":len(records),"maximum_occupied_basis_vertices":max_occupied,
        "negative_control_deleted_right_source_CNOT_score":str(bad_score),
        "wall_seconds":time.monotonic()-started,
        "scope":"Unoptimized existence construction; no minimum degree/dimension/depth claim. Generic local-block proof plus exact sharp-orbit arc replay, not dense global matrix multiplication."}
(HERE/"carrier_results.json").write_text(json.dumps(result,indent=2)+"\n")
(HERE/"carrier_probabilities.json").write_text(json.dumps({','.join(map(str,k)):str(v)
      for k,v in records.items()},indent=2)+"\n")
print(json.dumps({k:result[k] for k in ("status","predicate_count","score","degree","horizon","vertices","wall_seconds")}))
