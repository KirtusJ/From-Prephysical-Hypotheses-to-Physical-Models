"""Completion of the "replay" brief: every .py filed under Director_Z/candidate/Z5_Gram_Records at one commit.

Predicates (fixed before the first run):
 R1 each invocation, run in its own fresh copy of the candidate folder with the recorded cwd, flags and
    arguments, gives the recorded exit code (124 where the record is a timeout).
 R2 each result file is byte-identical to every committed run of it.
 Classes: IDENTICAL; PATH_ONLY (identical once the output path is replaced by a token); PREFIX (a timed-out
 run, where one of the two partial files is a prefix of the other); DIFFERENT; NO_COMMITTED_RESULT.
 Controls: C1 sha256(b"abc") = ba7816bf...; C2 a committed result with one byte altered must class DIFFERENT.
No program is edited. Usage: driver.py CLONE OUTROOT RECORDS.jsonl WORKERS [id ...]
"""
import concurrent.futures as cf, hashlib, json, os, shutil, subprocess, sys, time
CLONE, OUTROOT, REC, WORKERS = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
Z5 = os.path.join(CLONE, 'Director_Z/candidate/Z5_Gram_Records')
SP = '/tmp/claude-0/s/848288062034/scratchpad'
sha = lambda b: hashlib.sha256(b).hexdigest()
rd = lambda p: open(p, 'rb').read()
ROWS = {}
def row(i, prog, cwd, argv, committed=(), produced='OUT', timeout=600, want=0, flags='-B', text=None):
    ROWS[i] = dict(prog=prog, cwd=cwd, argv=argv, committed=list(committed), produced=produced, timeout=timeout,
                   want=want, flags=flags, text=text)
def std(i, d, name, runs, extra=(), pre=()):
    row(i, f'{d}/programs/{name}', d, [f'programs/{name}', *pre, 'OUT', *extra], [f'{d}/runs/{r}/result.txt' for r in runs])
for i, r in dict(closure='closure', imag_read='imag', imag_read_followup='imagf', network_T='net', network_T_v2='net2',
        network_rot='rot', network_class='cls', network_exact='exact', network_exact_followup='exactf',
        sequence_bisectors='seq', clocked_network='clock').items():
    std(i, 'G4', i + '.py', [r + '_run1', r + '_run2'])
for M in ('8', '12', '16', '24'):
    std('network_class2_M' + M, 'G4', 'network_class2.py', [f'cls2_M{M}_run1', f'cls2_M{M}_run2'], extra=[M])
D = 'G4/d8_clocked_intervention'
std('d8_check', D, 'd8_check.py', ['run1', 'run2']); std('d8_exact_followup', D, 'd8_exact_followup.py', ['exact1', 'exact2'], extra=['programs/d8_check.py'])
D = 'G4/f10_hidden_assignment'
std('f10', D, 'f10.py', ['run1', 'run2']); std('f10_followup', D, 'f10_followup.py', ['fu1', 'fu2'])
D = 'G4/g6_agreement_bit_7634254537'
std('agreement', D, 'agreement.py', ['run1', 'run2']); std('xread', D, 'xread.py', ['x1', 'x2'], extra=['programs'])
D = 'G4/g6_certificate_c550281'
std('recheck', D, 'recheck.py', ['run1', 'run2'], pre=['renou_gram_factor.zip'])
D = 'G4/o13_galois_rival'
std('galois', D, 'galois.py', ['run1', 'run2']); std('galois_followup', D, 'galois_followup.py', ['fu1', 'fu2'])
N = 'G4/network_clock/network_challenge'
row('nc_source_exact', N + '/source_network_exact.py', N, ['source_network_exact.py', 'OUT'], ['G4/runs/exact_run1/result.txt'])
row('nc_source_class2_M24', N + '/source_network_class2.py', N, ['source_network_class2.py', 'OUT', '24'], ['G4/runs/cls2_M24_run1/result.txt'])
row('G6_check_network_gates', 'G4/network_clock/network_builder/inputs/G6_check_network_gates.py', 'G4/network_clock/network_builder/inputs', ['G6_check_network_gates.py'], produced=None)
row('REPLAY', 'G4/network_clock/REPLAY.py', 'G4/network_clock', ['REPLAY.py', 'OUTDIR'], produced='REPLAY', flags='-IB')
C = 'G4/challenger/attempt1'
row('ch_t24', C + '/prog/t24.py', C + '/prog', ['t24.py', 'OUT'], [C + '/res_t24.txt'])
for M in ('8', '12'): row('ch_fam' + M, C + '/prog/fam.py', C + '/prog', ['fam.py', 'OUT', M], [C + f'/res_fam{M}.txt'])
row('ch_ex8', C + '/prog/ex8.py', C + '/prog', ['ex8.py'], [C + '/res_ex8.txt'], produced=C + '/res_ex8.txt')
R = 'G4/readback_challenge4_builder3/'
B = R + 'builder_whole_3'
row('rb_f10', B + '/prog/f10.py', B, ['prog/f10.py', 'OUT'], [B + '/run1/result.txt', B + '/rerun1/result.txt', B + '/director_rerun_f10.txt'])
row('rb_f10b', B + '/prog/f10b.py', B, ['prog/f10b.py', 'OUT'], [B + '/run2/result.txt', B + '/director_rerun_f10b.txt'])
B = R + 'challenger_whole_4'
row('rb_attack', B + '/prog/attack.py', B, ['prog/attack.py', 'run1.txt'], [B + '/runs/run1.txt', B + '/runs/run2.txt', B + '/director_rerun.txt'],
    produced=SP + '/chal_z5_whole_4/runs/run1.txt', text=(SP + '/chal_z5_whole_4/text', 'f086c5f'))
row('sorkin_v2', 'function/programs/sorkin_v2.py', 'function', ['programs/sorkin_v2.py', 'OUT'], ['function/runs/sorkin2_run1/result.txt', 'function/runs/sorkin2_run2/result.txt'])
B = 'builder_whole/attempt1'
row('bw1_d8_check', B + '/d8_check.py', B, ['d8_check.py', 'OUT'], [B + '/runs/run1.txt'])
row('bw1_d8_followup', B + '/d8_followup.py', B, ['d8_followup.py', 'OUT'], [B + '/runs/followup1.txt'])
B = 'builder_whole/attempt2'
for n in ('closure_iff', 'closure_AB'): row('bw2_' + n, f'{B}/prog/{n}.py', B, [f'prog/{n}.py', 'OUT'], [f'{B}/result_{n}_run1.txt'])
B = 'challenger_whole/attempt1'
row('cw1_chk', B + '/chk.py', B, ['chk.py', 'OUT'], [B + '/run1.txt'], flags='-IB')
B = 'challenger_whole/attempt2'; T2 = ('REL:' + B + '/text', '4b305ef')
row('cw2_attack', B + '/prog/attack.py', B + '/prog', ['attack.py'], [B + '/results_attack_run2.txt'], produced=B + '/results_attack_run2.txt', text=T2)
row('cw2_followup', B + '/prog/followup.py', B + '/prog', ['followup.py'], [B + '/results_followup.txt'], produced=B + '/results_followup.txt', text=T2)
row('cw2_attack_run1', B + '/prog/attack_run1.py', B + '/prog', ['attack_run1.py'], [B + '/results_attack_run1_TIMEOUT.txt'], produced=B + '/results_attack.txt', timeout=500, want=124, text=T2)
B = 'challenger_whole/attempt3'; W3 = SP + '/chal_z5_whole_3'
for n, k, t, w in (('chal', 1, 170, 124), ('chal2', 2, 115, 124), ('chal3', 3, 115, 0)):
    row('cw3_' + n, f'{B}/{n}.py', B, [n + '.py'], [f'{B}/results_run{k}.txt'], produced=f'{W3}/results_run{k}.txt', timeout=t, want=w, flags='-IB', text=(W3 + '/text', '8908d24'))
B = 'challenger_whole/attempt4'
for n in ('f1_f2_f3', 'f6_f10', 'f7_tally'):
    row('cw4_' + n, f'{B}/programs/{n}.py', B + '/programs', [n + '.py', 'OUT'], [f'{B}/results/{n}_run1.txt', f'{B}/results/readback/{n}.txt'])
row('cw4_ring12', B + '/programs/ring12.py', B + '/programs', ['ring12.py'], produced=None)
B = 'micro_review/new_statements_1'
row('micro_check', B + '/check.py', B, ['check.py'], [B + '/result.txt'], produced=SP + '/micro_z5_new_1/result.txt')

# added after the first batch: timed at about 7.5 min, so inside the brief's 10 min limit; the author stopped it, no result was committed
row('sorkin_v1_stopped', 'function/programs/sorkin_v1_stopped.py', 'function', ['programs/sorkin_v1_stopped.py', 'OUT'], timeout=1500)

def classify(new, old, path, timed_out):
    if new == old: return 'IDENTICAL'
    if path and new.replace(path.encode(), b'@') == __import__('re').sub(rb'/tmp/claude-0/\S+', b'@', old): return 'PATH_ONLY'
    if timed_out and (new.startswith(old) or old.startswith(new)): return 'PREFIX'
    return 'DIFFERENT'

NC = {  # program -> (step number, [(file in work, committed file)])
 'network_builder/check_network_carrier.py': (1, ['network_builder/results.json', 'network_builder/all_288_probabilities.json']),
 'network_challenge/check_network.py': (2, ['network_challenge/checks.json', 'network_challenge/ideal_joint_probabilities.json']),
 'network_challenge/check_bound_algebra.py': (3, ['network_challenge/bound_algebra.json']),
 'network_challenge/check_real_flag.py': (4, ['network_challenge/real_flag_results.json']),
 'network_challenge/compare_builder.py': (5, ['network_challenge/builder_comparison.json']),
 'recurrence/check_recurrence.py': (6, ['recurrence/result.json']),
 'fourth_root_math/check_fourth_roots.py': (7, ['fourth_root_math/local_network_results.json', 'fourth_root_math/all_288_probabilities.json']),
 'fourth_root_math/check_fourth_root_carrier.py': (8, ['fourth_root_math/carrier_results.json', 'fourth_root_math/carrier_probabilities.json']),
 'fourth_root_literature/check_algebra.py': (9, ['fourth_root_literature/algebra_results.json']),
 'fourth_root_literature/check_carrier_challenge.py': (10, ['fourth_root_literature/carrier_challenge_results.json']),
}
def run(i):
    r = ROWS[i]; base = os.path.join(OUTROOT, i); os.makedirs(base); fz = base + '/Z5'
    shutil.copytree(Z5, fz); od = base + '/out'; os.makedirs(od)
    p = r['produced']; out = od + '/result.txt'
    if p == 'REPLAY': out = None
    elif p is None: out = None
    elif p != 'OUT':
        out = p if p.startswith('/') else os.path.join(fz, p)
        if p.startswith('/'):
            os.makedirs(os.path.dirname(p), exist_ok=True)
            if os.path.exists(p): raise RuntimeError('stale ' + p)
        elif os.path.exists(out): os.remove(out)
    if r['text']:
        td, commit = r['text']; td = os.path.join(fz, td[4:]) if td.startswith('REL:') else td
        os.makedirs(td, exist_ok=True)
        for n in ('ANSWERS.md', 'MAP.md'):
            open(os.path.join(td, n), 'wb').write(subprocess.run(['git', '-C', CLONE, 'show', f'{commit}:Director_Z/candidate/Z5_Gram_Records/{n}'], check=True, capture_output=True).stdout)
    argv = [{'OUT': out, 'OUTDIR': od + '/replay'}.get(a, a) for a in r['argv']]
    cmd = [sys.executable, r['flags'], *argv]; t0 = time.time(); m0 = time.monotonic()
    with open(base + '/stdout.txt', 'xb') as so, open(base + '/stderr.txt', 'xb') as se:
        try: code = subprocess.run(cmd, cwd=os.path.join(fz, r['cwd']), stdout=so, stderr=se, timeout=r['timeout']).returncode
        except subprocess.TimeoutExpired: code = 124
    rec = dict(id=i, program=r['prog'], cwd=r['cwd'], cmd=' '.join(['python3', r['flags'], *[a.replace(base, '<fresh>') for a in argv]]),
               text_commit=r['text'][1] if r['text'] else None, timeout_s=r['timeout'], exit=code, exit_expected=r['want'],
               exit_ok=code == r['want'], seconds=round(time.monotonic() - m0, 2), stderr_tail=rd(base + '/stderr.txt')[-400:].decode(errors='replace'))
    recs = [rec]
    if p == 'REPLAY':
        rec['class'] = 'NO_COMMITTED_RESULT' if code else 'RUNNER_PASS'; rp = od + '/replay'
        rcpt = json.load(open(rp + '/receipt.json')); rec['receipt_status'] = rcpt.get('status')
        for prog, (k, files) in NC.items():
            q = dict(id='nc_' + prog.split('/')[1][:-3], program='G4/network_clock/' + prog, cwd='<work>', cmd='via REPLAY.py step %d' % k, exit_expected=0)
            if k > len(rcpt['commands']): q.update({'class': 'NOT_REACHED'}); recs.append(q); continue
            c = rcpt['commands'][k - 1]; q.update(exit=c['returncode'], exit_ok=c['returncode'] == 0, seconds=c['seconds'], outputs=[])
            pairs = [(rp + '/work/' + (f if k != 6 else 'recurrence/replayed_result.json'), f) for f in files]
            pairs.append((f'{rp}/{k}.stdout', f'portable_replay_fourth/{k}.stdout'))
            for a, b in pairs:
                b_ = os.path.join(Z5, 'G4/network_clock', b); fresh = os.path.getmtime(a) >= t0
                q['outputs'].append(dict(committed=b, sha256=sha(rd(a)), committed_sha256=sha(rd(b_)), rewritten=fresh,
                    **{'class': classify(rd(a), rd(b_), None, False) if fresh else 'NOT_REWRITTEN'}))
            cl = {o['class'] for o in q['outputs']}; q['class'] = 'IDENTICAL' if cl == {'IDENTICAL'} else 'DIFFERENT'; recs.append(q)
        return recs
    if out is None or not os.path.exists(out):
        rec['result_sha256'] = None; rec['class'] = 'NO_RESULT_WRITTEN' if r['committed'] else 'NO_COMMITTED_RESULT'; return recs
    new = rd(out); shutil.copy(out, od + '/kept_result.txt') if p != 'OUT' else None
    rec['result_sha256'] = sha(new)
    rec['outputs'] = [dict(committed=c, committed_sha256=sha(rd(os.path.join(Z5, c))), **{'class': classify(new, rd(os.path.join(Z5, c)), out, code == 124)}) for c in r['committed']]
    cl = [o['class'] for o in rec['outputs']]; rec['class'] = cl[0] if len(set(cl)) == 1 else 'MIXED ' + ','.join(cl)
    return recs

if __name__ == '__main__':
    assert sha(b'abc').startswith('ba7816bf')
    a = rd(os.path.join(Z5, 'G4/runs/closure_run1/result.txt')); assert classify(a[:-2] + bytes([a[-2] ^ 1]) + a[-1:], a, None, False) == 'DIFFERENT'
    ids = sys.argv[5:] or list(ROWS); os.makedirs(OUTROOT, exist_ok=True)
    with open(REC, 'x') as f, cf.ThreadPoolExecutor(WORKERS) as ex:
        futs = {ex.submit(run, i): i for i in ids}
        for fu in cf.as_completed(futs):
            try: recs = fu.result()
            except Exception as e: recs = [dict(id=futs[fu], **{'class': 'DRIVER_ERROR'}, error=repr(e))]
            for r in recs:
                f.write(json.dumps(r) + '\n'); f.flush(); print(r['id'], r.get('exit'), r.get('seconds'), r['class'], flush=True)
    print('DONE', flush=True)
