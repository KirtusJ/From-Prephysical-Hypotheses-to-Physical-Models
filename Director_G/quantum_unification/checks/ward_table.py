"""Cross-check numerical claims in the TeX comparison against both records."""
import json
from pathlib import Path
import re

here = Path(__file__).resolve().parent


def need(ok, problem):
    if not ok:
        raise RuntimeError(problem)


def compare(s, t, g):
    need(t['rank']==39 and t['decimal_places']==10 and t['threshold']=='9/10','setup')
    need(t['columns']==['minus_log10_weight','trace_floor','trace_ceil',
                        'subspace_dimension','list_length'],'columns')
    need([r[0] for r in t['rows']]==[1,2,4,6,8,12,16,24,32,48,64,96],'levels')
    lines = table(s).splitlines()
    need(len(lines)==len(t['rows']),'row count')
    for line,row in zip(lines,t['rows']):
        k,l,u,a,b = row
        need(0<l<u==l+1 and 0<a<=b,'brackets')
        m = re.fullmatch(r'([0-9]+)&\$([0-9]+)\.([0-9]{7})\$&([0-9]+)&([0-9]+)\\\\',line)
        need(m is not None,('format',k))
        n,i,j,p,q = map(int,m.groups())
        center = (i*10**7+j)*1000
        need([n,p,q]==[k,a,b] and center-500<l<u<center+500,('entry',k))
    need(g['rows']==g['projections']+g['packet_pairs'] and
         g['rejected_records']==g['rows']+3 and g['rejected_columns']==7,'guest controls')
    for phrase in [
        '$'+str(g['projections'])+'$ projection rows',
        '$'+str(g['packet_pairs'])+'$ packet rows',
        '$'+str(g['shell_points'])+'$ future null',
        '$'+str(g['nonzero_ordered'])+'$ packet pairs',
        '$r=39$ terms', 'at $r=15$', 'the seven prediction columns',
        'at $\\eps=10^{-8}$, three orthogonal unit tests']:
        need(s.count(phrase)==1,('anchor',phrase))


def table(s):
    left,right = '\\midrule\n','\\bottomrule'
    need(s.count(left)==s.count(right)==1,'markers')
    return s.split(left)[1].split(right)[0]


def main():
    s = (here.parent/'math'/'wrdcomputation.tex').read_text(encoding='utf-8')
    t,g = (json.loads((here/n).read_bytes())
           for n in ('concentration.json','transfer_guest.json'))
    compare(s,t,g)
    tab = table(s)
    edits = [tab[:j]+str((int(d)+1)%10)+tab[j+1:] for j,d in enumerate(tab) if d.isdigit()]
    edits += [tab.replace('&','',1), '\n'.join(reversed(tab.splitlines()))+'\n',
              tab.split('\n',1)[1], tab+tab.splitlines()[0]+'\n']
    for bad in edits:
        try:
            compare(s.replace(tab,bad),t,g)
        except RuntimeError:
            continue
        raise RuntimeError('accepted damaged table')
    print('PASS Q15C table',len(t['rows']),'rows,',len(edits),'rejected changes')


if __name__=='__main__':
    main()
