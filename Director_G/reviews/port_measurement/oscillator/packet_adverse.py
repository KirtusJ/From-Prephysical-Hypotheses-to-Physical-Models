"""Check the frozen oscillator fixtures without regenerating the dynamics."""
import zipfile, sys, math, json, tempfile, importlib.util
from pathlib import Path
from hashlib import sha256
from copy import deepcopy

def require(ok):
    if not ok:
        raise ArithmeticError("packet, reference or mutation mismatch")

def test(packet):
    reference=json.loads(Path(__file__).with_name('guard4.json').read_bytes())
    require(sha256(packet.read_bytes()).hexdigest()=='3151ae9c13adb10f5d3b4babda0b0d22cda09af02cfb87ce65d0c9b788816220')
    with zipfile.ZipFile(packet) as z, tempfile.TemporaryDirectory() as tmp:
        o=json.loads(z.read('results/two_mode_oscillator_results.json'))
        validator=z.extract('verify_packet.py',tmp)
        spec=importlib.util.spec_from_file_location("candidate",validator)
        module=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        audit=module.verify_oscillator_json
        audit(o)
        out={'rejections':{},'grid_errors':{}}
        for l in ('H2','H4'):
            x=o['two_dim_and_pointer_only']
            for k,name in [('1D_L1_grid256','common_1d'),('2D_L1','common_2d'),('2D_minus_1D_grid256_gain','gain')]:
                e=abs(x[l+'_'+k+('_pi' if name!='gain' else '')]-reference[l][name])
                require(e<1e-10)
                out['grid_errors'][l+'_'+name]=e
        for case in ['leakage','xonly','omit_ramp','empty_ramp','flip_35','delete_sigma','grid_gain']:
            t=deepcopy(o)
            st=t['steering_and_chsh_H2']
            rows=t['parity_loss_squeezing_H2']['1.00']['by_loss']
            if case=='leakage':t['setting_leakage_tau005']['0.01']=.9999
            if case=='xonly':rows['0.30']['CHSH_xonly']=0.
            if case=='omit_ramp':del st['switch_off_ramp_sig010']['0.10']
            if case=='empty_ramp':st['switch_off_ramp_sig010']={}
            if case=='delete_sigma':del st['by_sigma']['0.20']
            if case=='grid_gain':t['two_dim_and_pointer_only']['H2_2D_minus_1D_grid256_gain']=0.
            if case=='flip_35':
                v=rows['0.35']
                v['B_2mode']=v['B_xonly']
                v['CHSH_2mode']=2*math.hypot(v['A_mom'],v['B_2mode'])
            try:audit(t)
            except RuntimeError as e:out['rejections'][case]=str(e)
            else:out.setdefault('accepted',[]).append(case)
        print(json.dumps(out,indent=2))
        Path('packet_adverse.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
        require('accepted' not in out)
if __name__=='__main__':
    test(Path(sys.argv[1]))
