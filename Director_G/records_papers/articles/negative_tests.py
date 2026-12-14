"""Temporary negative tests. Run against an extracted, unchanged article packet."""
import hashlib,sys,subprocess as sp,shutil,tempfile,json
from pathlib import Path
import pymupdf
root=Path(__file__).resolve().parent
def test(root,old=False):
    for case in ['absent','stale','guest','axiom','tex','pdf']+([] if old else ['leanlog','leanfile','double','tick','pulse','figure','filmexit','support','interval','mask','direction','count','score','ground','inverse','late','scope','joint','trials','fixed','zero','cap','mobile','box','newscore']):
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp)/'trial'
            shutil.copytree(root,d)
            f=d/'SHA256SUMS'
            ev=d/'evidence'
            def swap(p,a,b):
                t=p.read_bytes()
                if a not in t:raise ValueError(a)
                p.write_bytes(t.replace(a,b,1))
            if case=='absent':f.unlink()
            elif case in ('tex','stale'):swap(d/'Memory.tex',b'is three.',b'is two.')
            elif case=='guest':swap(ev/'downstream_results.txt',b'DONE: exit 0',b'FAULT: exit 1')
            elif case=='axiom':
                j=ev/'check_blank.json'
                m=json.loads(j.read_text())
                m['axioms']['cyclic']=['sorryAx']
                j.write_text(json.dumps(m))
            elif case=='pdf':
                p=d/'Memory.pdf'
                with pymupdf.open(p) as doc:
                    page=doc[0];r=page.search_for('is three.')[0]
                    page.add_redact_annot(r)
                    page.apply_redactions()
                    page.insert_text((r.x0,r.y1-2),'is two.',fontsize=10)
                    if 'is two.' not in page.get_text():raise RuntimeError('edit')
                    b=doc.tobytes()
                p.write_bytes(b)
            elif case=='leanlog':swap(ev/'Crossed.log',b'Quot.sound',b'sorryAx')
            elif case=='leanfile':swap(ev/'Counterfactual.lean',b'1555',b'1554')
            elif case=='double':
                p=ev/'downstream_results.txt'
                p.write_bytes(p.read_bytes()+b'\n'+p.read_bytes().splitlines()[-1])
            elif case=='tick':swap(ev/'cross_schedule.csv',b'489,1419',b'490,1419')
            elif case=='pulse':swap(ev/'cross_results.txt',b'DONE: exit 0',b'FAULT: exit 1')
            elif case=='filmexit':swap(ev/'film_results.txt',b'DONE: exit 0',b'FAULT: exit 1')
            elif case=='support':swap(ev/'EdgeProof.log',b'Quot.sound',b'sorryAx')
            elif case=='interval':swap(d/'Memory.tex',b'0.66798',b'0.67598')
            elif case=='direction':swap(ev/'area.log',b'47756800',b'47756801')
            elif case=='mask':swap(d/'Downstream.tex',b'401408',b'401409')
            elif case=='count':swap(d/'Memory.tex',rb'666\,640',rb'666\,641')
            elif case=='score':swap(ev/'grid.log',b'0.670284414',b'0.770284414')
            elif case=='ground':swap(d/'Grounding.md',b'The two published',b'The two published papers remain unchanged. The two published')
            elif case=='inverse':swap(d/'Returning.tex',b'is $0.8$.',b'is $0.9$.')
            elif case=='late':swap(ev/'LateSign.log',b'Quot.sound',b'sorryAx')
            elif case=='scope':swap(ev/'Allocation.lean',b'tailUpper',b'tailWeaker')
            elif case=='joint':swap(ev/'late_sign.log',b'17920',b'17919')
            elif case=='trials':swap(ev/'trials.log',b'772356',b'772357')
            elif case=='fixed':swap(d/'Memory.tex',b'0.12375',b'0.13375')
            elif case=='zero':swap(ev/'Allocation.log',b'does not depend on any axioms',b'depends on axioms: [sorryAx]')
            elif case=='cap':swap(d/'Returning.tex',rb'\cos^2(\min\{m_jd,\pi/4\})',rb'\cos^2(m_jd)')
            elif case=='mobile':swap(d/'Downstream.tex',b'$32,33$ & $-15$',b'$32,33$ & $-14$')
            elif case=='box':swap(ev/'decoderbox.log',b'1504706560',b'1504706559')
            elif case=='newscore':swap(d/'Memory.tex',b'0.66361715',b'0.66361716')
            elif case=='figure':shutil.copyfile(d/'storage.pdf',d/'film.pdf')
            if case not in ['absent','stale']:
                names=[s.split('  ')[1] for s in f.read_text().splitlines()]
                f.write_bytes(''.join(hashlib.sha256((d/n).read_bytes()).hexdigest()+'  '+n+'\n' for n in names).encode())
            res=sp.run([sys.executable,'-IBO','-X','utf8','verify.py'],cwd=d,capture_output=True)
            print(case,'accepted' if not res.returncode else 'rejected',res.stderr.decode(errors='replace').splitlines()[-1:][0:1],flush=True)
            if (res.returncode==0)!=(old and case!='stale'):raise RuntimeError((case,res.stdout[-220:],res.stderr[-300:]))
            expected={'absent':'missing SHA256SUMS','stale':'Memory.tex','guest':'guest status downstream',
                      'axiom':'recorded proof BlankReturn','tex':'TeX claim','pdf':'PDF claim',
                      'leanlog':'declarations Crossed','leanfile':'source or toolchain Counterfactual',
                      'double':'guest header downstream','tick':'P1','pulse':'guest status cross','figure':'reviewed file film.pdf','filmexit':'guest status film','support':'declarations EdgeProof','interval':'TeX claim','mask':'reviewed file Downstream.tex','direction':'reviewed file evidence/area.log',
                      'count':'typeset decision table','score':'score disagreement','ground':'grounding duplication',
                      'inverse':'joint inverse TeX','late':'declarations LateSign','scope':'source or toolchain Allocation',
                      'joint':'reviewed file evidence/late_sign.log','trials':'reviewed file evidence/trials.log',
                      'fixed':'TeX claim','zero':'declarations Allocation','cap':'discrimination cap','mobile':'moving code TeX','box':'reviewed file evidence/decoderbox.log','newscore':'TeX claim 0.66361715'}
            if not old and ('ValueError: '+expected[case]).encode() not in res.stderr:
                raise ValueError(('wrong reason',case,res.stderr[-300:]))
if __name__=='__main__':test(root)
