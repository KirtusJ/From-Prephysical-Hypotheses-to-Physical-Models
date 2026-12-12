"""Run repaired copies in an output directory, retaining commands/hashes/exits."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse, datetime, hashlib, importlib.metadata, json, os, subprocess, sys, time

SOURCE=Path(__file__).resolve().parent
parser=argparse.ArgumentParser();parser.add_argument('--outdir',default=str(SOURCE.parent/'repaired-replay'))
OUT=Path(parser.parse_args().outdir).resolve();OUT.mkdir(parents=True,exist_ok=True)
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1',PYTHONUNBUFFERED='1')
names=['replay_01_ground_state_and_twoport.py','replay_02_thermal_disproof.py',
       'replay_03_kurtosis_aliases_and_benchmarks.py','replay_04_finite_bias_noise_and_inference.py']
metadata={'python':sys.version,'executable':sys.executable,'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'versions':{d.metadata['Name']:d.version for d in importlib.metadata.distributions()},
    'inputs_sha256':{n:hashlib.sha256((SOURCE/n).read_bytes()).hexdigest() for n in names+['generate_paper_figures.py','numerical_contracts.py','test_repairs.py']},
    'scope':'New repair copies, separate from unmodified submitted v2 replay.'}
(OUT/'environment.json').write_text(json.dumps(metadata,indent=2)+'\n')

def run(name):
    command=[sys.executable,str(SOURCE/name)]
    if name=='generate_paper_figures.py':command+=['--results',str(OUT/'results'),'--outdir',str(OUT/'figures')]
    start=time.monotonic()
    with (OUT/(name+'.stdout.log')).open('w') as stdout,(OUT/(name+'.stderr.log')).open('w') as stderr:
        result=subprocess.run(command,cwd=OUT,env=env,stdout=stdout,stderr=stderr)
    record={'program':name,'source_sha256':hashlib.sha256((SOURCE/name).read_bytes()).hexdigest(),
        'command':command,'cwd':str(OUT),'exit_code':result.returncode,'wall_seconds':time.monotonic()-start,
        'stdout':name+'.stdout.log','stderr':name+'.stderr.log'}
    (OUT/(name+'.execution.json')).write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps(record),flush=True);return record

with ThreadPoolExecutor(max_workers=3) as pool:results=list(pool.map(run,names))
if all(r['exit_code']==0 for r in results):results.append(run('generate_paper_figures.py'))
results.append(run('test_repairs.py'))
(OUT/'execution_results.json').write_text(json.dumps(results,indent=2)+'\n')
sys.exit(0 if len(results)==6 and all(r['exit_code']==0 for r in results) else 1)
