"""Compare study file ownership and hashes. No typesetting or validation of theorems."""
from pathlib import Path
from hashlib import sha256
import argparse,json,re
root=Path(__file__).resolve().parents[1]
studies={'Q1':'Foundations','Q2':'Records','Q3':'Gravity','Q4':'Capture','Q5':'Cones',
         'Q6':'Layer','Q7':'Energy','Q8':'Hidden','Q8B':'FiniteWave','Q8C':'FixedMagnitude','Q8D':'ScalarGeometry',
         'Q10B':'ClockMemory','Q10C':'FieldPhase','Q11':'FieldVisits','Q11B':'FieldReturn','Q12':'Polarization',
         'Q13':'Stress','Q13B':'Spectrum','Q13C':'Duration','Q14':'Channel','Q14B':'Range','Q14C':'Flat',
         'Q15':'Radiation','Q15B':'Spectral','Q15C':'Ward','Q15D':'Phase','Q15E':'Flux','Q16A':'Cylinder',
         'Q16B':'Drives','Q16C':'Timing','Q16D':'Rings','Q16E':'Motion','Q17':'Radial','Q18':'Soldered','Q19':'Transit','Q20':'Folds','Q21':'Inclusion','Q22':'Transmission','Q23':'Link','Q24':'Rigid','Q25':'Bundle','Q26':'Deform','Q27':'Family','Q28':'Common','Q29':'Central','Q30':'Assessment'}
def need(ok,s):
    if not ok:raise RuntimeError(s)
def digest(p):
    return sha256(p.read_bytes()).hexdigest()
def inventory():
    pdf=root/'output'/'pdf'
    need({p.stem for p in root.glob('*.tex')}==set(studies.values()),'main files')
    owners={}
    result={}
    published=set()
    for name,stem in studies.items():
        main=root/(stem+'.tex')
        compose=root/'checks'/('compose'+('' if name=='Q1' else '_'+stem.lower())+'.py')
        files=list(pdf.glob(name+' - *.pdf'))
        need(len(files)==1,(name,'expected one PDF'))
        published.add(files[0])
        inputs=re.findall(r'\\input\{(math/[a-zA-Z0-9_-]+)\}',main.read_text(encoding='utf-8'))
        need(inputs and len(inputs)==main.read_text(encoding='utf-8').count(r'\input{'),(name,'inputs'))
        entries=[main,compose,files[0]]
        for x in inputs:
            path=x+'.tex'
            need(path.casefold() not in owners,(name,'shared input',path))
            owners[path.casefold()]=name
            entries.append(root/path)
        result[name]={p.relative_to(root).as_posix():digest(p) for p in entries}
    need(set(pdf.glob('*.pdf'))==published,'extra PDF')
    need({p.relative_to(root).as_posix().casefold() for p in (root/'math').glob('*.tex')}==set(owners),'unused input')
    return result,len(owners)
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--save',type=Path,help='write a candidate inventory for review')
    a=ap.parse_args()
    inv,n=inventory()
    if a.save:
        a.save.write_bytes((json.dumps(inv,indent=2,ensure_ascii=False)+'\n').encode())
    else:
        saved=json.loads(Path(__file__).with_suffix('.json').read_bytes())
        need(inv==saved,('study inventory mismatch',[k for k in set(inv)|set(saved) if inv.get(k)!=saved.get(k)]))
    print('PASS',len(inv),'studies and',n,'distinct section inputs. Inventory only.')
if __name__=='__main__': main()
