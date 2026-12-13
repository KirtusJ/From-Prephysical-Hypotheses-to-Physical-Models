"""Adverse QA probes in temporary directories, independent of saved producer results."""
from pathlib import Path as P
import json,sys,shutil,tempfile,subprocess
src=P('v202').resolve()
tests=[('baseline',None,None),('falsify_gap_error',['01','trace_shift_gap_regression','abs_err'],1),
       ('change_det',['05','fluctuation_work_certification','d4_counterexample','krylov_det'],0),
       ('reverse_counterexample',['05','fluctuation_work_certification','thm12a_norm_counterexample','V'],1),
       ('empty_violations',['05','stability_sandwich_1000','violations'],{}),
       ('empty_record',['01','v_system'],{})]
results={}
for tag,key,value in tests:
    with tempfile.TemporaryDirectory() as d:
        root=P(d)
        shutil.copytree(src/'results',root/'results')
        shutil.copyfile(src/'CLAIM_CROSSWALK.md',root/'CLAIM_CROSSWALK.md')
        if key:
            f=root/'results'/('replay_'+key[0]+'_results.json')
            doc=json.loads(f.read_text())
            x=doc
            for k in key[1:-1]:x=x[k]
            x[key[-1]]=value
            f.write_text(json.dumps(doc))
        p=subprocess.run([sys.executable,'-B','-O','-X','utf8',str(src/'verify_crosswalk.py')],cwd=d,
            capture_output=True,encoding='utf8')
        results[tag]=[p.returncode,(p.stdout+p.stderr).strip().splitlines()[-1]]
P('validator.json').write_text(json.dumps(results,indent=2))
print(results)
