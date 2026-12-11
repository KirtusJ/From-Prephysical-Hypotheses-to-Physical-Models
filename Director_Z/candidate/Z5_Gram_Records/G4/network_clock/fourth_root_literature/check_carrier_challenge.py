"""Small source-aware challenge of the new homogeneous carrier.

Does not import/run the other lane's module top-level or overwrite its files.
Checks the independently derived complete tick-two factorization, not only
matrix rank; tests why naive product local flags are not a monoidal emulator.
The all-clock operator proof is in challenge.md.
"""
from pathlib import Path
import ast
import hashlib
import json
import sys
from itertools import product
import sympy as s

HERE=Path(__file__).resolve().parent
SOURCE=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else HERE.parent/'fourth_root_math'/'check_fourth_root_carrier.py'
tree=ast.parse(SOURCE.read_text(),filename=str(SOURCE))
defs=[]
for node in tree.body:
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='started' for t in node.targets):
        break
    defs.append(node)
ns={'__file__':str(SOURCE)}
exec(compile(ast.Module(body=defs,type_ignores=[]),str(SOURCE),'exec'),ns)

# At t=2 normalization is sqrt(48)^2=48.  Bell x Bell x plus x plus
# has 16 equally weighted basis entries, each normalized amplitude1/4,
# hence each Gaussian numerator is12.
expected={}
for data_l,data_r,pad_a,pad_b2 in product((0,1),repeat=4):
    loc=(2*data_l+pad_a,2*data_l,2*data_r+pad_b2,16*data_r)
    expected[loc]=(12,0)
source_matches=[]
for x,z in product(range(1,4),range(1,7)):
    observed,_=ns['evolve'](x,z,2)
    source_matches.append(observed==expected)

# A naive independently prepared local realification flag for each side does
# not simulate even the Y tensor Y correlator of a shared real Bell vector.
I=s.eye(2)
Y=s.Matrix([[0,-s.I],[s.I,0]])
bell=s.Matrix([1,0,0,1])/s.sqrt(2)
complex_corr=s.simplify((bell.H*s.kronecker_product(Y,Y)*bell)[0])
J=s.Matrix([[0,-1],[1,0]])
Y_im=s.Matrix([[0,-1],[1,0]])
RY=s.kronecker_product(s.zeros(2),I)+s.kronecker_product(Y_im,J)
# dataA,flagA,dataC,flagC ordering, each local flag sharp0.
flagged_bell=s.zeros(16,1)
flagged_bell[0]=1/s.sqrt(2)
flagged_bell[10]=1/s.sqrt(2)
local_corr=s.simplify((flagged_bell.T*s.kronecker_product(RY,RY)*flagged_bell)[0])
checks={
    'all18_complete_source_vectors_equal_explicit_factorization':all(source_matches),
    'source_vector_has_16_expected_nonzero_entries':len(expected)==16,
    'source_numerator_norm_matches48_squared':sum(a*a+b*b for a,b in expected.values())==48**2,
    'original_bell_Y_Y_is_minus_one':complex_corr==-1,
    'naive_product_local_flags_give_zero':local_corr==0,
    'naive_product_flag_emulator_mismatch_is_detected':complex_corr!=local_corr,
}
out={'all_pass':all(checks.values()),'checks':checks,
     'reviewed_script_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
     'original_correlator':str(complex_corr),'naive_product_local_flag_correlator':str(local_corr),
     'scope':'Source-aware finite controls. The naive flag failure is an example, not a general impossibility proof; the full E1 exclusion needs its stated theorem.'}
(HERE/'carrier_challenge_results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
assert out['all_pass']
