"""Fresh-clone replay of the programs filed under Director_Z/candidate/Z5_Gram_Records/.

Sub-director "replay", 11 December 2026.

Predicates (fixed before the first run):
 R1 Each in-scope invocation, run with `python3 -B` (or `-IB` where the record says `-I`/`-IB`) in a fresh
    copy of the candidate folder, exits 0 (or exits as recorded: 124 for the two challenger runs whose record
    is a timeout).
 R2 The result file it writes is byte-identical to the committed result named in the row.
 R3 Where two committed runs exist (run1, run2), they are byte-identical to each other.
 Controls: C1 sha256 of b"abc" starts ba7816bf (known answer). C2 a deliberately altered copy of one
    committed result compares as DIFFERENT (forced failure of the comparator).

Method. For each row: copy the whole candidate folder (1.8 MB) into <outroot>/<id>/Z5, delete in the copy
any committed file the program writes to a fixed path, run the program from the recorded cwd with the
recorded arguments (output paths redirected into <outroot>/<id>/out/ where the program takes the path as an
argument), with the recorded timeout or 600 s, and record exit code, seconds, sha256. No program is edited.
Usage: python3 -B replay.py OUTROOT RECORD_JSONL id [id ...]   (RECORD_JSONL is opened with 'x')
"""
import hashlib, json, os, shutil, subprocess, sys, time

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
Z5 = os.path.join(REPO, 'Director_Z', 'candidate', 'Z5_Gram_Records')
ATT3_TMP = '/tmp/claude-0/s/848288062034/scratchpad/chal_z5_whole_3'

# id: (cwd rel Z5, argv (OUT = redirected output path, Z = fresh Z5 root), committed result rel Z5 or None,
#      second committed run or None, produced-file rel Z5 if written to a fixed path, timeout, expected exit, flags)
G = 'programs/'; R = 'G4/runs/'  # first run used 'G4/programs/' with cwd G4: harness error, exit 2 on 9 rows, kept in b1.jsonl
ROWS = {
 'closure':      ('G4', [G+'closure.py', 'OUT'], R+'closure_run1/result.txt', R+'closure_run2/result.txt'),
 'imag_read':    ('G4', [G+'imag_read.py', 'OUT'], R+'imag_run1/result.txt', R+'imag_run2/result.txt'),
 'imag_read_followup': ('G4', [G+'imag_read_followup.py', 'OUT'], R+'imagf_run1/result.txt', R+'imagf_run2/result.txt'),
 'network_T':    ('G4', [G+'network_T.py', 'OUT'], R+'net_run1/result.txt', R+'net_run2/result.txt'),
 'network_T_v2': ('G4', [G+'network_T_v2.py', 'OUT'], R+'net2_run1/result.txt', R+'net2_run2/result.txt'),
 'network_rot':  ('G4', [G+'network_rot.py', 'OUT'], R+'rot_run1/result.txt', R+'rot_run2/result.txt'),
 'network_class':('G4', [G+'network_class.py', 'OUT'], R+'cls_run1/result.txt', R+'cls_run2/result.txt'),
 'network_class2_M8':  ('G4', [G+'network_class2.py', 'OUT', '8'], R+'cls2_M8_run1/result.txt', R+'cls2_M8_run2/result.txt'),
 'network_class2_M12': ('G4', [G+'network_class2.py', 'OUT', '12'], R+'cls2_M12_run1/result.txt', R+'cls2_M12_run2/result.txt'),
 'network_class2_M16': ('G4', [G+'network_class2.py', 'OUT', '16'], R+'cls2_M16_run1/result.txt', R+'cls2_M16_run2/result.txt'),
 'network_class2_M24': ('G4', [G+'network_class2.py', 'OUT', '24'], R+'cls2_M24_run1/result.txt', R+'cls2_M24_run2/result.txt'),
 'network_exact':('G4', [G+'network_exact.py', 'OUT'], R+'exact_run1/result.txt', R+'exact_run2/result.txt'),
 'network_exact_followup': ('G4', [G+'network_exact_followup.py', 'OUT'], R+'exactf_run1/result.txt', R+'exactf_run2/result.txt'),
 'sequence_bisectors': ('G4', [G+'sequence_bisectors.py', 'OUT'], R+'seq_run1/result.txt', R+'seq_run2/result.txt'),
 'clocked_network': ('G4', [G+'clocked_network.py', 'OUT'], R+'clock_run1/result.txt', R+'clock_run2/result.txt'),
 'nc_source_network_exact': ('G4/network_clock/network_challenge', ['source_network_exact.py', 'OUT'], R+'exact_run1/result.txt', None),
 'nc_source_network_class2_M24': ('G4/network_clock/network_challenge', ['source_network_class2.py', 'OUT', '24'], R+'cls2_M24_run1/result.txt', None),
 'd8_check':     ('G4/d8_clocked_intervention', ['programs/d8_check.py', 'OUT'], 'G4/d8_clocked_intervention/runs/run1/result.txt', 'G4/d8_clocked_intervention/runs/run2/result.txt'),
 'd8_exact_followup': ('G4/d8_clocked_intervention', ['programs/d8_exact_followup.py', 'OUT', 'programs/d8_check.py'], 'G4/d8_clocked_intervention/runs/exact1/result.txt', 'G4/d8_clocked_intervention/runs/exact2/result.txt'),
 'f10':          ('G4/f10_hidden_assignment', ['programs/f10.py', 'OUT'], 'G4/f10_hidden_assignment/runs/run1/result.txt', 'G4/f10_hidden_assignment/runs/run2/result.txt'),
 'f10_followup': ('G4/f10_hidden_assignment', ['programs/f10_followup.py', 'OUT'], 'G4/f10_hidden_assignment/runs/fu1/result.txt', 'G4/f10_hidden_assignment/runs/fu2/result.txt'),
 'agreement':    ('G4/g6_agreement_bit_7634254537', ['programs/agreement.py', 'OUT'], 'G4/g6_agreement_bit_7634254537/runs/run1/result.txt', 'G4/g6_agreement_bit_7634254537/runs/run2/result.txt'),
 'xread':        ('G4/g6_agreement_bit_7634254537', ['programs/xread.py', 'OUT', 'programs'], 'G4/g6_agreement_bit_7634254537/runs/x1/result.txt', 'G4/g6_agreement_bit_7634254537/runs/x2/result.txt'),
 'recheck':      ('G4/g6_certificate_c550281', ['programs/recheck.py', 'renou_gram_factor.zip', 'OUT'], 'G4/g6_certificate_c550281/runs/run1/result.txt', 'G4/g6_certificate_c550281/runs/run2/result.txt'),
 'galois':       ('G4/o13_galois_rival', ['programs/galois.py', 'OUT'], 'G4/o13_galois_rival/runs/run1/result.txt', 'G4/o13_galois_rival/runs/run2/result.txt'),
 'galois_followup': ('G4/o13_galois_rival', ['programs/galois_followup.py', 'OUT'], 'G4/o13_galois_rival/runs/fu1/result.txt', 'G4/o13_galois_rival/runs/fu2/result.txt'),
 'ch_t24':       ('G4/challenger/attempt1/prog', ['t24.py', 'OUT'], 'G4/challenger/attempt1/res_t24.txt', None),
 'ch_fam8':      ('G4/challenger/attempt1/prog', ['fam.py', 'OUT', '8'], 'G4/challenger/attempt1/res_fam8.txt', None),
 'ch_fam12':     ('G4/challenger/attempt1/prog', ['fam.py', 'OUT', '12'], 'G4/challenger/attempt1/res_fam12.txt', None),
 'ch_ex8':       ('G4/challenger/attempt1/prog', ['ex8.py'], 'G4/challenger/attempt1/res_ex8.txt', None, 'G4/challenger/attempt1/res_ex8.txt'),
 'G6_check_network_gates': ('G4/network_clock/network_builder/inputs', ['G6_check_network_gates.py'], None, None),
 'sorkin_v2':    ('function', ['programs/sorkin_v2.py', 'OUT'], 'function/runs/sorkin2_run1/result.txt', 'function/runs/sorkin2_run2/result.txt'),
 'bw1_d8_check': ('builder_whole/attempt1', ['d8_check.py', 'OUT'], 'builder_whole/attempt1/runs/run1.txt', None),
 'bw1_d8_followup': ('builder_whole/attempt1', ['d8_followup.py', 'OUT'], 'builder_whole/attempt1/runs/followup1.txt', None),
 'bw2_closure_iff': ('builder_whole/attempt2', ['prog/closure_iff.py', 'OUT'], 'builder_whole/attempt2/result_closure_iff_run1.txt', None),
 'bw2_closure_AB': ('builder_whole/attempt2', ['prog/closure_AB.py', 'OUT'], 'builder_whole/attempt2/result_closure_AB_run1.txt', None),
 'cw1_chk':      ('challenger_whole/attempt1', ['chk.py', 'OUT'], 'challenger_whole/attempt1/run1.txt', None, None, 600, 0, 'I'),
 'cw2_attack':   ('challenger_whole/attempt2/prog', ['attack.py'], 'challenger_whole/attempt2/results_attack_run2.txt', None, 'challenger_whole/attempt2/results_attack_run2.txt', 600, 0, 'TEXT2'),
 'cw2_followup': ('challenger_whole/attempt2/prog', ['followup.py'], 'challenger_whole/attempt2/results_followup.txt', None, 'challenger_whole/attempt2/results_followup.txt', 600, 0, 'TEXT2'),
 'cw3_chal':     ('challenger_whole/attempt3', ['chal.py'], 'challenger_whole/attempt3/results_run1.txt', None, 'TMP:results_run1.txt', 170, 124, 'I,TEXT3'),
 'cw3_chal2':    ('challenger_whole/attempt3', ['chal2.py'], 'challenger_whole/attempt3/results_run2.txt', None, 'TMP:results_run2.txt', 115, 124, 'I,TEXT3'),
 'cw3_chal3':    ('challenger_whole/attempt3', ['chal3.py'], None, None, 'TMP:results_run3.txt', 115, 0, 'I,TEXT3'),
}

def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

def run(outroot, rid):
    row = ROWS[rid] + (None,) * (8 - len(ROWS[rid]))
    cwd_rel, argv, committed, committed2, fixed, timeout, want, flags = row
    timeout = timeout or 600; want = want or 0; flags = (flags or '').split(',')
    base = os.path.join(outroot, rid); os.makedirs(base)
    fz = os.path.join(base, 'Z5'); shutil.copytree(Z5, fz)
    od = os.path.join(base, 'out'); os.makedirs(od)
    produced = None
    if fixed and fixed.startswith('TMP:'):
        if os.path.exists(ATT3_TMP): shutil.rmtree(ATT3_TMP)
        os.makedirs(os.path.join(ATT3_TMP, 'text'))
        produced = os.path.join(ATT3_TMP, fixed[4:])
    elif fixed:
        os.remove(os.path.join(fz, fixed)); produced = os.path.join(fz, fixed)
    if 'TEXT3' in flags:
        for n in ('ANSWERS.md', 'MAP.md'): shutil.copy(os.path.join(Z5, n), os.path.join(ATT3_TMP, 'text', n))
    if 'TEXT2' in flags:
        td = os.path.join(fz, 'challenger_whole', 'attempt2', 'text'); os.makedirs(td, exist_ok=True)
        for n in ('ANSWERS.md', 'MAP.md'): shutil.copy(os.path.join(Z5, n), os.path.join(td, n))
    args = []
    for a in argv:
        if a == 'OUT':
            produced = os.path.join(od, 'result.txt'); args.append(produced)
        else:
            args.append(a)
    py = ['python3', '-IB' if 'I' in flags else '-B']
    cwd = os.path.join(fz, cwd_rel)
    t0 = time.monotonic()
    try:
        p = subprocess.run(py + args, cwd=cwd, capture_output=True, timeout=timeout)
        code, so, se = p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        code, so, se = 124, e.stdout or b'', e.stderr or b''
    dt = round(time.monotonic() - t0, 2)
    open(os.path.join(base, 'stdout.txt'), 'xb').write(so)
    open(os.path.join(base, 'stderr.txt'), 'xb').write(se)
    rec = {'id': rid, 'cmd': ' '.join(py + [a.replace(base, '<fresh>') for a in args]), 'cwd': cwd_rel,
           'timeout_s': timeout, 'exit': code, 'exit_expected': want, 'seconds': dt}
    if produced and os.path.exists(produced):
        keep = os.path.join(od, 'produced_' + os.path.basename(produced))
        if produced != os.path.join(od, 'result.txt'): shutil.copy(produced, keep)
        rec['result_sha256'] = sha(produced)
    else:
        rec['result_sha256'] = None
    if committed:
        c = os.path.join(Z5, committed); rec['committed'] = committed; rec['committed_sha256'] = sha(c)
        rec['identical'] = rec['result_sha256'] == rec['committed_sha256']
    if committed2:
        rec['run1_eq_run2'] = sha(os.path.join(Z5, committed)) == sha(os.path.join(Z5, committed2))
    rec['stderr_tail'] = se.decode(errors='replace')[-300:]
    return rec

if __name__ == '__main__':
    assert hashlib.sha256(b'abc').hexdigest().startswith('ba7816bf')  # C1
    outroot, recfile, ids = sys.argv[1], sys.argv[2], sys.argv[3:]
    with open(recfile, 'x') as f:
        for rid in ids:
            rec = run(outroot, rid); f.write(json.dumps(rec) + '\n'); f.flush()
            print(json.dumps({k: rec.get(k) for k in ('id', 'exit', 'seconds', 'identical', 'run1_eq_run2')}), flush=True)
