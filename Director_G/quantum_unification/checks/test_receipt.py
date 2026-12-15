"""Adverse checks of the Lean receipt reader on disposable copies only."""
from pathlib import Path
import json
import runpy
import shutil
import tempfile

base=Path(__file__).resolve().parents[1]


def main():
    with tempfile.TemporaryDirectory() as t:
        root=Path(t)
        shutil.copytree(base/'lean',root/'lean')
        a=root/'checks'
        a.mkdir()
        for f in ('replay.py','verify_lean.py','lean.json'):
            shutil.copyfile(base/'checks'/f,a/f)
        check=runpy.run_path(str(a/'replay.py'))['sources']
        check()

        def mutation(name,callback):
            sample=json.loads((base/'checks'/'lean.json').read_bytes())
            callback(sample)
            (a/'lean.json').write_text(json.dumps(sample),encoding='utf-8')
            try:
                check()
            except RuntimeError:
                return
            raise RuntimeError('accepted '+name)

        def swap(x):
            declarations=x['proofs']['DensityGain']['axioms']
            k=next(iter(declarations))
            declarations['Mislabel.'+k]=declarations.pop(k)

        def omit(x):
            x['proofs']['DensityJets']['axioms'].popitem()
            x['total']-=1

        mutation('replaced name',swap)
        mutation('omitted name with count edited',omit)
        mutation('bad axiom',lambda x:next(iter(x['proofs']['DensityLoops']['axioms'].values())).append('sorryAx'))
        mutation('Mathlib',lambda x:x.update(mathlib='1'*40))
        mutation('version',lambda x:x.update(version='Lean 4.19.0'))
        mutation('count',lambda x:x.update(total=10))
        mutation('sha',lambda x:x['proofs']['DensityFusion'].update(sha256='0'*64))
        print('PASS seven altered receipts rejected. No compiler run in this test.')


if __name__=='__main__':
    main()
