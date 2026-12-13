"""Read the packet as data only. Independent spin, coordinates and loss check."""
from pointer import states,basis,np,json,Path
from guard3 import validate,require,close
import sys,zipfile,math
def audit(o):
    validate(o)
    st=o['steering_and_chsh_H2']
    require(set(st['by_sigma'])=={'0.00','0.10','0.20'},'noise keys')
    require(set(st['switch_off_ramp_sig010'])=={'0.00','0.05','0.08','0.10','0.12','0.15'},'ramp keys')
    for table in ['by_sigma','switch_off_ramp_sig010']:
        for k,v in st[table].items():
            close(v['S'],v['A']**2+v['B']**2,1e-12,k)
            close(v['CHSH'],2*(3*v['A_chsh']+v['B_chsh'])/math.sqrt(10),1e-12,k)
    for k,a,b in [('0.10',1.014738,2.004329),('0.15',0.984856,1.955017)]:
        row=st['switch_off_ramp_sig010'][k]
        close(row['S'],a,5.1e-7,k)
        close(row['CHSH'],b,5.1e-7,k)
    close(st['by_sigma']['0.20']['S'],.994737,5.1e-7,'high noise')
def run(path):
    with zipfile.ZipFile(path) as z:
        o=json.loads(z.read('results/two_mode_oscillator_results.json'))
    audit(o)
    from copy import deepcopy
    out={'rejections':{}}
    for case in ['leakage','xonly','omit_ramp','empty_ramp','flip_35','delete_sigma']:
        t=deepcopy(o)
        st=t['steering_and_chsh_H2']
        rows=t['parity_loss_squeezing_H2']['1.00']['by_loss']
        if case=='leakage':t['setting_leakage_tau005']['0.01']=.9999
        if case=='xonly':rows['0.30']['CHSH_xonly']=0.
        if case=='omit_ramp':del st['switch_off_ramp_sig010']['0.10']
        if case=='empty_ramp':st['switch_off_ramp_sig010']={}
        if case=='delete_sigma':del st['by_sigma']['0.20']
        if case=='flip_35':
            v=rows['0.35']
            v['B_2mode']=v['B_xonly']
            v['CHSH_2mode']=2*math.hypot(v['A_mom'],v['B_2mode'])
        try:audit(t)
        except RuntimeError as e:out['rejections'][case]=str(e)
        else:raise RuntimeError('accepted '+case)
    for ns in (2,4):
        label='H'+str(ns)
        s=states(68,48,ns)[4]
        x=np.arange(256)*20/256-10
        a,b=basis(x,68).T,basis(x,48)
        signs=[1,-1,-1,1][:ns]
        signed=sum(t*abs(a@c@b)**2 for t,c in zip(signs,s))*(20/256)**2
        one=float(abs(signed.sum(axis=1)).sum())
        two=float(abs(signed).sum())
        old=o['midpoint_pi'][label]['l1_1d']
        close(two,o['two_dim_and_pointer_only'][label+'_2D_L1_pi'],1e-10,label)
        close(one,.5644 if ns==2 else .4748,5e-5,label)
        out[label]=dict(common_1d=one,common_2d=two,gain=two-one,fine_1d=old)
        if ns!=2:continue
        i,j=np.indices(s.shape[1:])
        N=i+j
        P=abs(s[0])**2+abs(s[1])**2
        Z=abs(s[0])**2-abs(s[1])**2
        close(float(abs(Z-P*(-1.)**N).sum()),0,1e-11,'occupied sector')
        out['loss']={}
        for k,row in o['parity_loss_squeezing_H2']['0.00']['by_loss'].items():
            g=float(k)
            # Independently thin each mode in the original spin basis.
            def parity(n):
                return np.array([math.fsum((-1)**l*math.comb(m,l)*(1-g)**l*g**(m-l)
                                            for l in range(m+1)) for m in range(n)])
            kernel=np.outer(parity(68),parity(48))
            plain=float((P*kernel).sum())
            corr=float((Z*kernel).sum())
            close(plain,float((P*(2*g-1)**N).sum()),1e-11,k)
            close(corr,row['B_2mode'],1e-10,k)
            out['loss'][k]=dict(parity=plain,spin_parity=corr)
    print(out)
    Path('guard4.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':run(Path(sys.argv[1]))
