"""Read-only integrity checks for the six Neon records. Standard library only."""
import json, hashlib, re, sys
from pathlib import Path
here=Path(__file__).resolve().parent
def demand(ok,key):
    if not ok:
        raise ValueError(key)
def parse(p):
    return json.loads(p.read_bytes())
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def verify(root):
    manifest = root / 'SHA256SUMS.txt'
    listed = set()
    for line in manifest.read_text(encoding='utf8').splitlines():
        h,n = line.split('  ',1)
        p = (root/n).resolve()
        demand(p.is_relative_to(root) and n not in listed and digest(p)==h,n)
        listed.add(n)
    count = 89 + int((root/'Neon-Candidate-Record.pdf').is_file())
    demand(len(listed)==count and 'SHA256SUMS.txt' not in listed,'manifest count')
    a = parse(root/'candidate_closeout/audit_output.json')
    demand(all(a['totals']['qa_checks_'+k]==104 for k in ('scheduled','executed','evaluable','passed')),'author QA')
    demand((root/'spacetime.svg').read_bytes()==(root/'candidate_closeout/figures/fig3_pgc_spacetime.svg').read_bytes().replace(b'0 0 960 560',b'0 0 960 584'),'viewport')
    guests=metrics=adverse=0
    for rec in a['passes'].values():
        b = (root/'candidate_closeout'/rec['relative_dir']).resolve()
        for name,k in [('checks_output.json','checks_output'),('guest_run/verification.json','verification_json'),('guest_run/serial.log','serial_log'),('fidelity_record.json','fidelity_record')]:
            demand(digest(b/name)==rec[k+'_sha256'],(b,name))
        r=parse(b/'guest_run/verification.json')
        s=(b/'guest_run/serial.log').read_text(encoding='utf8',errors='replace')
        demand(s.count('Research ended DONE: exit 0')==1 and 'ended FAULT' not in s and 'KERNEL STOPPED:' not in s,'exit')
        demand(r['elf_sha256']==rec['elf_sha256'] and re.search(r'starting Research \(\d+ bytes, SHA-256 '+r['elf_sha256']+r'\)',s),b)
        demand(r['kernel_sha256']==rec['kernel_sha256'] and r['kernel_sha256']+' (measured; equal' in s,'kernel')
        pairs=re.findall(r'^[A-Z0-9_]+_CHECK +(\S+) +(-?\d+) *$',s,re.M)
        demand(len(pairs)==len(set(k for k,_ in pairs))==rec['metrics_verified']==r['metrics_verified_count'],(b,'metrics',len(pairs)))
        demand({k:int(v) for k,v in pairs}==r['guest_metrics'],'transcript vs receipt')
        bad=r['fail_closed_audit']
        demand(len(bad)==7 and all(v['rejected'] is True for v in bad.values()),'negative checks')
        metrics+=len(pairs)
        adverse+=len(bad)
        guests+=1
    demand((guests,metrics,adverse)==(6,346,42),'archive totals')
    for k in a['corrigenda'].values():
        demand(digest(root/'candidate_closeout'/k['relative_path'])==k['sha256'],'corrigendum')
    for k in a['generated_figures'].values():
        demand(digest(root/'candidate_closeout'/k['path'])==k['sha256'],'figure')
    r=parse(root/'reference67/checks_output.json')['REF2_pgc_exact_reference_growth']['exhaustive_by_L']
    primitive={}
    for n in range(1,16):
        primitive[n]=2**n-sum(primitive[d] for d in range(1,n) if not n%d)
    demand(sorted(map(int,r))==list(range(3,14))+[15],'sizes')
    for n,b in r.items():
        demand(primitive[int(n)]==b['aperiodic_states']==b['unique_grown']+b['multi_sym']+b['multi_asym'],n)
        demand(b['unique_exact_clock_L']==b['unique_grown'] and b['unique_drifting']==b['wipeouts']==0,n)
    demand(sum(b['aperiodic_states'] for b in r.values())==48948,'aperiodic total')
    demand(sum(b['unique_grown'] for b in r.values())==47283,'unique total')
    native=[7,8,9,10,11,13,15]
    g=parse(root/'reference67/guest_run/verification.json')['guest_metrics']
    demand(sum(primitive[n] for n in native)==44826,'native subset')
    demand(all(g[f'ref2_L{n}_unique']==r[str(n)]['unique_grown'] for n in native),'guest subset vs host')
    demand(sum(g[f'ref2_L{n}_unique'] for n in native)==43839,'native successes')
    demand(r['15']['unique_grown']==31875 and primitive[15]==32730,'size 15')
    links=0
    for n in listed:
        if not n.endswith('.md'):
            continue
        f=root/n
        for url in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf8')):
            if '://' in url or url.startswith('#'):
                continue
            t=(f.parent/url.split('#')[0]).resolve()
            demand(t.is_relative_to(root) and t.exists(),(n,url))
            links+=1
    print(f'PASS {len(listed)} digests, {guests} receipts, {metrics} serial values, {adverse} recorded rejections, {links} local links, 48948 inputs and 47283 successes')
if __name__=='__main__':
    verify(here)
