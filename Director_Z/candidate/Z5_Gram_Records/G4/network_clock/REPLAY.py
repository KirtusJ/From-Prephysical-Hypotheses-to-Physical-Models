"""Portable replay of the focused Z5 network continuation, preserving inputs."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys
import time

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    if not __debug__: raise SystemExit('Run with assertions enabled, not -O.')
    if len(sys.argv)!=2: raise SystemExit('Usage: python -IB REPLAY.py NEW_OUTPUT_DIRECTORY')
    source=Path(__file__).resolve().parent
    out=Path(sys.argv[1]).resolve()
    out.mkdir(parents=True,exist_ok=False)
    work=out/'work'; work.mkdir()
    for folder in ('network_builder','network_challenge','recurrence',
                   'fourth_root_math','fourth_root_literature'):
        shutil.copytree(source/folder,work/folder)
    prior={name:sha(source/name) for name in (
        'network_builder/all_288_probabilities.json',
        'network_challenge/ideal_joint_probabilities.json',
        'fourth_root_math/all_288_probabilities.json',
        'fourth_root_math/carrier_probabilities.json')}
    commands=[
        ['network_builder/check_network_carrier.py'],
        ['network_challenge/check_network.py'],
        ['network_challenge/check_bound_algebra.py'],
        ['network_challenge/check_real_flag.py'],
        ['network_challenge/compare_builder.py'],
        ['recurrence/check_recurrence.py','recurrence/replayed_result.json'],
        ['fourth_root_math/check_fourth_roots.py'],
        ['fourth_root_math/check_fourth_root_carrier.py'],
        ['fourth_root_literature/check_algebra.py'],
        ['fourth_root_literature/check_carrier_challenge.py'],
    ]
    receipt={'python':sys.version,'source':str(source),'output':str(out),'commands':[]}
    for i,args in enumerate(commands,1):
        start=time.monotonic()
        result=subprocess.run([sys.executable,'-IB',*args],cwd=work,capture_output=True,text=True,timeout=240)
        (out/f'{i}.stdout').write_text(result.stdout)
        (out/f'{i}.stderr').write_text(result.stderr)
        receipt['commands'].append({'argv':args,'returncode':result.returncode,
            'seconds':round(time.monotonic()-start,3),
            'stdout_sha256':sha(out/f'{i}.stdout'),'stderr_sha256':sha(out/f'{i}.stderr')})
        print(json.dumps(receipt['commands'][-1]),flush=True)
        (out/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
        if result.returncode: raise SystemExit(result.returncode)
    receipt['probability_table_hashes']={name:{'expected':value,'observed':sha(work/name)} for name,value in prior.items()}
    if not all(v['expected']==v['observed'] for v in receipt['probability_table_hashes'].values()):
        raise ValueError('A probability table changed in replay')
    receipt['status']='PASS'
    receipt['scope']='Portable exact computations; mathematical generality rests on the included proofs. Formal Lean checks have separate receipts.'
    (out/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print('PASS: ten computations and four probability tables reproduced.')

if __name__=='__main__': main()
