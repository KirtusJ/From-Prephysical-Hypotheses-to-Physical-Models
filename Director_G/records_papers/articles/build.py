from pathlib import Path
import subprocess as sp,sys,re,os
import pymupdf as fitz
root=Path(__file__).resolve().parent
os.chdir(root)
os.environ.update(SOURCE_DATE_EPOCH='1797206400',FORCE_SOURCE_DATE='1')
for name in sys.argv[1:]:
    for _ in range(2):
        run=sp.run(['pdflatex','-shell-restricted','-interaction=nonstopmode','-halt-on-error',name+'.tex'],capture_output=True)
        if run.returncode: print(run.stdout.decode(errors='replace')[-1100:]);sys.exit(1)
    log=Path(name+'.log').read_text(encoding='utf8',errors='replace')
    print(name, [x[:100] for x in log.splitlines() if any(s in x for s in ['Warning','Overfull','Underfull','Missing character','Error:'])][:8])
    doc=fitz.open(name+'.pdf')
    print('info',doc.metadata['title'],doc.metadata['author'])
    print('pages',[(p.number+1,len(p.get_text()),int(max([0]+[i[3] for i in p.get_text('blocks') if i[1]<730 and i[1]>48]))) for p in doc])
    for p in doc:p.get_pixmap(matrix=fitz.Matrix(.75,.75)).save(f'{name}{p.number+1}.png')
