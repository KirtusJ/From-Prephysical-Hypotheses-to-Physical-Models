"""Compare both numerical tables in the TeX against the stored evidence.

The main replay recomputes those inputs separately. This check ties rows
and rounding to source. It does not infer validity of the continuum proofs.
"""
from decimal import Decimal as D, localcontext
import json, re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
pi = D("3.1415926535897932384626433832795028841971693993751")


def need(x, msg):
    if not x:
        raise RuntimeError(msg)


def rows(txt, name):
    part = txt.split(r'\label{tab:'+name+'}')
    need(len(part)==2 and r'\end{tabular}' in part[1], ('table', name))
    body = part[1].split(r'\end{tabular}')[0].split(r'\midrule')[1]
    body = body.split(r'\bottomrule')[0]
    return [s.strip() for s in body.splitlines() if s.strip()]


def latex(v):
    c,e = format(D(v), '.8e').split('e')
    return '$'+c+(r'\times10^{'+str(int(e))+'}' if int(e) else '')+'$'


def expected():
    data = json.loads((root/'checks/gap_cost.json').read_bytes())
    a=[]
    for line in data['table']:
        def val(name):
            x,y=line[name]
            need(D(0)<D(x)<D(y) and latex(x)==latex(y),('interval',name))
            return latex(x)
        a.append(' & '.join(['$'+line['mu']+'$',val('stationary'),val('short_time_gain')])+r'\\')
    d=json.loads((root/'guest/logs/Q14B_Range.json').read_bytes())
    b=[]
    for line in d['payload'][:-1]:
        label,*entries=line.split()
        need(label=='Q14B','row')
        n,c,m,e,h,q=map(int,entries)
        if n in (8,16,32,64,128):
            b.append(f"{n} & {2*pi*n*n/c:.5f} & {D((2*n)**5*e)/(m*m):.4f}"
                     f" & {D((n+2)**5*q)/(h*h):.4f}"+r'\\')
    need((len(a),len(b))==(7,5),'row count')
    return {'mass':a,'disc':b}


def compare(txt,ref):
    for name,tab in ref.items():
        lines=rows(txt,name)
        need([' '.join(s.split()) for s in lines]==tab,('source',name))


def main():
    txt=(root/'math/gapcomputation.tex').read_text(encoding='utf-8')
    with localcontext() as c:
        c.prec=45
        ref=expected()
    compare(txt,ref)
    n=0
    for name in ref:
        for line in rows(txt,name):
            start=line.find('&')+1
            for i in range(start,len(line)):
                if line[i].isdigit():
                    bad=line[:i]+str((int(line[i])+1)%10)+line[i+1:]
                    try:
                        compare(txt.replace(line,bad,1),ref)
                    except RuntimeError:
                        n+=1
                    else:
                        raise RuntimeError('accepted changed numerical digit')
    print('PASS 12 manuscript rows and',n,'single-digit alterations rejected')


if __name__=='__main__':
    main()
