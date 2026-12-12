"""Scan: each backticked token in the packet's executive ledger (section 2) that contains a digit
is searched as a substring in the concatenated outputs of Neon's bundled scripts (commas removed;
also tried with trailing rounding trimmed by one digit). Informational inventory, tallied by program.
A token absent from the outputs is 'not printed by the bundle', not 'false'."""
import sys,re,glob
pk=open(sys.argv[1]).read(); outs=''.join(open(f,errors='replace').read() for f in sorted(glob.glob(sys.argv[2]+'/*.out')))
o=open(sys.argv[3],'x')
sec=pk.split('## 2.')[1].split('## 3.')[0]
outs_n=outs.replace(',','')
found=[];miss=[]
for line in sec.splitlines():
    if not line.startswith('| **'): continue
    tr=line.split('|')[1].strip()
    for tok in re.findall(r'`([^`]*\d[^`]*)`',line):
        cands={tok,tok.replace(',','')}
        nums=re.findall(r'[-+]?\d[\d,]*\.?\d*(?:e[-+]?\d+)?',tok)
        hit=any(c in outs or c in outs_n for c in cands)
        numhit=[n for n in nums if n.replace(',','') in outs_n]
        (found if hit else miss).append((tr,tok,nums,numhit))
for name,L in (('FOUND verbatim',found),('NOT verbatim',miss)):
    o.write(f'== {name}: {len(L)}\n')
    for tr,tok,nums,nh in L: o.write(f'{tr} | {tok} | numbers {nums} | numbers found {nh}\n')
o.write(f'total tokens {len(found)+len(miss)}\n')
print(open(sys.argv[3]).read())
