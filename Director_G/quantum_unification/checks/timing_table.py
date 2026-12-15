"""Compare every printed grid minimum and figure coordinate with the Arb export."""
import json
from pathlib import Path
import re

here=Path(__file__).resolve().parent

def need(ok,msg):
    if not ok:raise RuntimeError(msg)

def fixed(x,n=6):
    a=abs(x)
    return ('-' if x<0 else '')+f'{a//10**n}.{a%10**n:0{n}d}'

def coords(rows,c):
    return ' '.join('('+f'{k/16:.4f}'.rstrip('0').rstrip('.')+','+fixed(y[c])+')' for k,*y in rows)

def compare(got,want):
    need(len(got)==len(want),'number of fields')
    for i,(a,b) in enumerate(zip(got,want)):
        if a!=b:raise RuntimeError(f'displayed value {i} differs')

def main():
    data=json.loads((here/'timing_values.json').read_bytes())
    display=(here.parent/'math'/'timdisplay.tex').read_text(encoding='utf-8')
    result=(here.parent/'math'/'timtest.tex').read_text(encoding='utf-8')
    a=data['integers']
    need(f"(n_j)=({','.join(map(str,a))})" in display,'spectrum')
    need(str(a[-1])+r'\pi/4096' in result,'bandwidth')
    need('1/16' in result and str(data['grid']+15) in result,'spacing')
    labels=['Zero tilt','Positive tilt','Negative tilt','Symmetric mixture',
            'Mixture, uniform reference','Mixture, sine reference']
    cols=re.findall(r'(?m)^([^&\n]+) & (\d+) & \$(-?\d+\.\d+)\$\\\\$',result)
    want=[v for l,j,y in zip(labels,data['min_j'],data['grid_min']) for v in [l,str(j),fixed(y)]]
    vals=[v for row in cols for v in row]
    compare(vals,want)
    for fld in ('theta_cost','pure_cost'):
        need(('$' if fld=='theta_cost' else r'$\log12=')+fixed(data[fld])+'$' in display,fld)
    extra=[fixed(x,10) for x in data['at_1_1e10']]+[
        fixed(data['interpolation_up'],9),fixed(data['flat_short_sup_up']),
        str(data['flat_length']),str(data['sine_length']),fixed(data['flat_boundary_1e4'],4),
        *[fixed(x) for x in data['slope']]]
    need(all(v in result for v in extra),'auxiliary values')
    panels=[data['graph'],*data['zoom']]
    need([len(q) for q in panels]==[511,65,65],'panel sizes')
    need([r[0] for r in panels[0]]==list(range(16,4097,8)),'wide grid')
    for rows,start in zip(panels[1:],[139,247]):
        need([r[0] for r in rows]==list(range(16*start,16*start+65)),'zoom grid')
    expected=[(name,coords(panel,c)) for panel in panels
              for c,name in enumerate(('pure','mixed'))]
    actual=re.findall(r'\\draw\[(pure|mixed)\] plot coordinates \{([^{}]+)\};',result)
    compare(actual,expected)
    need(result.count('plot coordinates')==6,'extra curve')
    need(r'\draw[goal] (1,.18)--(256,.18);' in result,'goal')
    # Perturb each table field and each individual plotted x and y token.
    flat=vals+[s for _,p in actual for s in re.findall(r'-?\d+(?:\.\d+)?',p)]
    ref=want+[s for _,p in expected for s in re.findall(r'-?\d+(?:\.\d+)?',p)]
    compare(flat,ref)
    for i,x in enumerate(flat):
        flat[i]='0' if x!='0' else '1'
        try: compare(flat,ref)
        except RuntimeError: pass
        else: raise RuntimeError(f'altered field {i} accepted')
        flat[i]=x
    print('PASS six rows, six curves,',sum(len(q)*2 for q in panels),
          'points and',len(flat),'single-field comparator rejections')

if __name__=='__main__':main()
