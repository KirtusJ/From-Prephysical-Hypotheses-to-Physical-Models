"""Additional checks for the new Paper 2 parity tables and leakage values.
Usage: python -BO guard3.py packet.zip or python -BO guard3.py two_mode_oscillator_results.json
Keep midpoint.json and residual_port.json alongside this program.
"""
import math,sys,json,zipfile
from pathlib import Path
from copy import deepcopy
root=Path(__file__).resolve().parent
def require(ok,why):
    if not ok:raise RuntimeError(why)
def close(x,y,tol,why):
    require(type(x) in (float,int) and math.isfinite(x) and abs(x-y)<=tol,why)
def validate(o):
    m=json.loads((root/'midpoint.json').read_bytes())
    leak=json.loads((root/'residual_port.json').read_bytes())['68']
    rows=o['setting_leakage_tau005']
    require(set(rows)=={'0.00','0.01','0.05','0.10','0.20'},'leakage keys')
    for k,x in rows.items():
        true=next(r['delta'] for r in leak if r['epsilon']==float(k))
        close(x,true,1e-7,'trace distance '+k)
    tab=o['parity_loss_squeezing_H2']
    require(set(tab)=={'0.00','0.85','1.00'},'squeeze keys')
    for s,row in tab.items():
        require(set(row['by_loss'])=={'0.00','0.10','0.20','0.30','0.35','0.50'},'loss keys')
        for g,v in row['by_loss'].items():
            for name,B in [('2mode','2mode'),('xonly','xonly')]:
                close(v['CHSH_'+name],2*math.hypot(v['A_mom'],v['B_'+B]),2e-10,'XZ optimum')
            if s in ('0.00','1.00'):
                q=m['rows']['r'+s[0]+'_loss'+str(int(g[-2:]))]
                for name,i in [('A_mom',0),('B_2mode',2),('CHSH_2mode',3),('B_xonly',5),('CHSH_xonly',6)]:
                    close(v[name],float(q[i].split()[0].strip('[')),1.2e-5,'midpoint '+s+' '+g+' '+name)
    require(tab['1.00']['by_loss']['0.35']['CHSH_xonly']<2<tab['1.00']['by_loss']['0.35']['CHSH_2mode'],'35 percent split')
def run(path):
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:o=json.loads(z.read('results/two_mode_oscillator_results.json'))
    else:o=json.loads(path.read_bytes())
    validate(o)
    for i in range(4):
        altered=deepcopy(o)
        row=altered['parity_loss_squeezing_H2']['1.00']['by_loss']['0.30']
        if i==0:altered['setting_leakage_tau005']['0.01']=.9999
        if i==1:row['CHSH_xonly']=0
        if i==2:row['A_mom']=float('nan')
        if i==3:
            row['B_xonly']=.1
            row['CHSH_xonly']=2*math.hypot(.1,row['A_mom'])
        try:validate(altered)
        except RuntimeError as e:print('rejected',i,str(e))
        else:raise RuntimeError('accepted mutation')
    print('Supplement passed. This checks the new numerical fields, not the interpretation.')
if __name__=='__main__':run(Path(sys.argv[1]))
