"""Audit already inspected release scripts in a temporary copy. Supply packet (4) ZIP."""
from pathlib import Path as P
import sys,os,zipfile,tempfile,subprocess,hashlib,json
from countercheck import check,difference,np
sha=lambda x:hashlib.sha256(x).hexdigest()
def run(path):
    out=dict(archive=sha(path.read_bytes()))
    check(out['archive']=='3bb78b9c4abdabcba3d13bb969ae42a10adc5b19e4bed804bdb914f24f06bf84')
    with zipfile.ZipFile(path) as z,tempfile.TemporaryDirectory() as tmp:
        d=P(tmp)
        names=z.namelist()
        check(z.testzip() is None and len(set(names))==len(names)==32)
        manifest={n:h for h,n in [l.split('  ',1) for l in z.read('SHA256SUMS.txt').decode().splitlines()]}
        check(len(manifest)==31 and set(names)==set(manifest)|{'SHA256SUMS.txt'})
        for n,h in manifest.items():
            check(h==sha(z.read(n)) and '__pycache__' not in n and not n.endswith('.pyc'))
            check((d/n).resolve().is_relative_to(d.resolve()))
        key=next(n for n in names if n.startswith('Port_') and n.endswith('.pdf'))
        out["paper2"]=sha(z.read(key))
        z.extractall(d)
        def execute(s):
            r=subprocess.run([sys.executable,'-BO',s],cwd=d,env=dict(os.environ,OPENBLAS_NUM_THREADS='1',PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1'),capture_output=True)
            if r.returncode:raise RuntimeError((s,r.stderr[-1500:]))
            print(s,'ok',flush=True)
        execute('verify_packet.py')
        saved=d/'results'
        saved.rename(d/'original')
        saved.mkdir()
        # Original outputs are removed from the working directory by moving to a sibling copy within tmp.
        for s in sorted(n for n in names if n.startswith('replay_') and n.endswith('.py')):execute(s)
        execute('verify_packet.py')
        out['fresh']={}
        for f in sorted(saved.glob('*.json')):
            diff=difference(json.loads((d/'original'/f.name).read_bytes()),json.loads(f.read_bytes()))
            out['fresh'][f.name]=dict(numeric=len(diff),max_scaled=max(diff))
        check(len(out['fresh'])==9)
        u,v=[np.load(a/'table2_raw_trials.npz',allow_pickle=False) for a in [saved,d/'original']]
        check(u.files==v.files)
        out['trials']={k:float(np.max(np.abs(u[k].astype(float)-v[k].astype(float)))) for k in u.files}
        u.close();v.close()
        p=saved/'two_mode_oscillator_results.json'
        original=(d/'original'/p.name).read_bytes()
        out['mutations']={}
        import math
        for case in ['leakage','xonly','omit_ramp','empty_ramp','flip_35','delete_sigma']:
            o=json.loads(original)
            st=o['steering_and_chsh_H2']
            rows=o['parity_loss_squeezing_H2']['1.00']['by_loss']
            if case=='leakage':o['setting_leakage_tau005']['0.01']=.9999
            if case=='xonly':rows['0.30']['CHSH_xonly']=0.
            if case=='omit_ramp':del st['switch_off_ramp_sig010']['0.10']
            if case=='empty_ramp':st['switch_off_ramp_sig010']={}
            if case=='delete_sigma':del st['by_sigma']['0.20']
            if case=='flip_35':
                v=rows['0.35']
                v['B_2mode']=v['B_xonly']
                v['CHSH_2mode']=2*math.hypot(v['A_mom'],v['B_2mode'])
            p.write_text(json.dumps(o))
            run1=subprocess.run([sys.executable,'-BO','verify_packet.py'],cwd=d,env=dict(os.environ,OPENBLAS_NUM_THREADS='1',PYTHONUTF8='1'),capture_output=True)
            out['mutations'][case]='accepted' if not run1.returncode else run1.stderr.decode().strip().splitlines()[-1]
        print(out['mutations'])
    P('release4.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':run(P(sys.argv[1]))
