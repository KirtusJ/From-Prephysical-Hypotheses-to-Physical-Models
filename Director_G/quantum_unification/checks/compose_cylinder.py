"""Typeset the article, then check its navigation, text and page geometry."""
import argparse
import collections
import hashlib
import os
from pathlib import Path
import re
import subprocess as sp
import sys
import tempfile

import pymupdf as fitz

root=Path(__file__).resolve().parents[1]
title='Localized preparations and the asymptotic metric in cylindrical quantum gravity'
name=f'Q16A - {title}.pdf'


def need(ok, problem):
    if not ok:
        raise RuntimeError(problem)


def checkdoc(pdf):
    links=collections.Counter()
    toc=pdf.get_toc()
    need(len(pdf)>=12 and len(toc)>=14,'missing pages or sections')
    for level,heading,page in toc:
        need(1<=page<=len(pdf) and heading and level>=1,('bad outline',level,heading,page))
    need(toc[-1][1]=='References' and toc[-1][2]==len(pdf),'bibliography placement')
    for num,page in enumerate(pdf,1):
        txt=page.get_text()
        need(len(txt)>380 and '??' not in txt and '\ufffd' not in txt,('text',num))
        need(all(ord(c)>=32 or c in '\n\r\t' for c in txt),('control character',num))
        need(abs(page.rect.width-612)<1 and abs(page.rect.height-792)<1,('page size',num))
        if num>1:
            need(str(num) in txt.splitlines()[-5:],('pagination',num))
        for x0,y0,x1,y1,*_ in page.get_text('words'):
            need(x0>=68 and x1<=544 and y0>=24 and y1<=766,('margins',num,x0,y0,x1,y1))
        for a in page.get_links():
            if a['kind']==fitz.LINK_URI:
                need(a['uri'].startswith('https://'),'non-HTTPS reference')
                links[a['uri']]+=1
            else:
                need(a['kind'] in (fitz.LINK_GOTO,fitz.LINK_NAMED)
                     and 0<=a.get('page',-1)<len(pdf),('unresolved',num,a))
                links[a['page']]+=1
    need(sum(isinstance(k,str) for k in links)>=12,'reference count')
    return links


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',type=Path,default=root/'output/pdf'/name)
    args=parser.parse_args()
    with tempfile.TemporaryDirectory() as t:
        d=Path(t)
        env=dict(os.environ,SOURCE_DATE_EPOCH='1797292800')
        if sys.platform=='win32' and 'FONTCONFIG_FILE' not in env:
            config=d/'fonts.conf'
            config.write_text('<?xml version="1.0"?><fontconfig><cachedir prefix="relative">cache</cachedir></fontconfig>',encoding='utf-8')
            env['FONTCONFIG_FILE']=str(config)
        r=sp.run(['tectonic','--keep-logs','--outdir',t,'Cylinder.tex'],cwd=root,
                 env=env,capture_output=True,timeout=240)
        need(r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')[-800:])
        log=(d/'Cylinder.log').read_text(encoding='utf-8',errors='replace')
        warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
        need(not warnings,warnings[:10])
        diag=[s for s in r.stderr.decode(errors='replace').splitlines()
              if 'error:' in s.lower() or 'warning:' in s.lower()]
        need(not diag,diag[:4])
        original=fitz.open(stream=(d/'Cylinder.pdf').read_bytes(),filetype='pdf')
        before=checkdoc(original)
        original.set_metadata({'title':title,'author':'OpenAI Codex',
            'subject':'Research study Q16.A. Program directed by Kirtus Justus.',
            'creator':'Tectonic','creationDate':"D:20261215000000+00'00'"})
        data=original.tobytes(garbage=3,deflate=True,no_new_id=True)
        final=fitz.open(stream=data,filetype='pdf')
        after=checkdoc(final)
        need(before==after and original.get_toc()==final.get_toc(),'navigation changed')
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_bytes(data)
        print('PASS',len(final),'pages',sum(after.values()),'links',len(final.get_toc()),
              'bookmarks',hashlib.sha256(data).hexdigest())


if __name__=='__main__':
    main()
