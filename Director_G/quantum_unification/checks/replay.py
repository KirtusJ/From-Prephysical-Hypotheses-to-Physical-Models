"""Replay the selected small comparisons from a clean copy of this directory.
Python 3.11+. No downloads, imports from previous sessions or automatic guest
boots. See README.md for data inputs and the separate Lean build."""
from pathlib import Path
from hashlib import sha256
import ast,re,json,sys,tempfile,subprocess as sp,argparse
here=Path(__file__).resolve().parent
root=here.parent
def need(ok,s):
    if not ok:raise RuntimeError(s)
def read(path):return json.loads(path.read_bytes())

def run(args,output=None):
    with tempfile.TemporaryDirectory() as tmp:
        ans=Path(tmp)/'answer.json'
        flags=['--save',str(ans)] if output else []
        r=sp.run([sys.executable,'-IBO','-X','utf8',*args,*flags],cwd=root,capture_output=True,
                 encoding='utf8',timeout=200)
        need(r.returncode==0,(r.stderr+r.stdout)[-1500:])
        need('PASS' in r.stdout,r.stdout[-900:])
        if output:
            need(read(ans)==read(here/(output+'.json')),f'{output} mismatch')
        print(r.stdout.strip().splitlines()[-1],flush=True)

def sources():
    # Compare the receipt against the source directives and the build plan.
    # This cannot authenticate a forged compiler transcript or replace Lean.
    script=ast.parse((here/'verify_lean.py').read_text(encoding='utf-8'))
    plan={v.targets[0].id:ast.literal_eval(v.value) for v in script.body
          if isinstance(v,ast.Assign) and isinstance(v.targets[0],ast.Name)
          and v.targets[0].id in ('modules','pin')}
    modules=plan['modules']
    data=read(here/'lean.json')
    need(data['mathlib']==plan['pin'] and '4.19.0' in data['version'] and
         '6caaee842e94' in data['version'],'Lean or Mathlib revision')
    files={f.stem for f in (root/'lean').glob('*.lean')}
    need(files==set(data['proofs'])==set(modules),'module names')
    n=0
    for mod,rec in data['proofs'].items():
        src=(root/'lean'/(mod+'.lean')).read_bytes()
        need(rec['sha256']==sha256(src).hexdigest(),mod)
        text=src.decode('utf-8')
        ns=re.search(r'^namespace (\w+)\s*$',text,re.MULTILINE)
        need(ns is not None,mod)
        names=re.findall(r'^#print axioms ([\w.]+)[ \t]*$',text,re.MULTILINE)
        need(names==modules[mod].split(),('source queries',mod))
        expected=[ns[1]+'.'+name for name in names]
        need(list(rec['axioms'])==expected,('receipt declarations',mod))
        for decl,axs in rec['axioms'].items():
            need(type(axs) is list and len(set(axs))==len(axs) and
                 set(axs)<={'propext','Quot.sound','Classical.choice'},decl)
            n+=1
    need(data['total']==n,'declaration count')
    print(f'Lean source/receipt comparison {n} declarations across {len(files)} files. No compiler run in this step.')
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--delft',type=Path,help='directory with unmodified run1.zip and run2.zip from 4TU')
    a=ap.parse_args()
    sources()
    run(['checks/test_receipt.py'])
    run(['checks/studies.py'])
    for file,result in [('short_panel','panel'),('panel40','panel40'),('bell','bell'),('tree','tree'),('stream','stream'),
                        ('random_width','random_width')]:
        run([f'checks/{file}.py'],result)
    run(['guest/check_blank.py'])
    run(['guest/check_ternary.py'],'ternary')
    run(['guest/check_cells.py'])
    run(['guest/check_tidal.py'],'tidal')
    run(['checks/thresholds.py'],'thresholds')
    run(['checks/roundtrip.py'],'roundtrip')
    run(['checks/ceilings.py'],'ceilings')
    run(['checks/probes.py'],'probes')
    run(['guest/check_probes.py'])
    run(['checks/angle.py'],'angle')
    run(['checks/optical.py'],'optical')
    run(['checks/diamonds.py'],'diamonds')
    run(['checks/periods.py'],'periods')
    run(['checks/distance.py'],'distance')
    run(['checks/pairs.py'],'pairs')
    run(['guest/check_cones.py'])
    run(['checks/layer.py'],'layer')
    run(['guest/check_layer.py'])
    run(['checks/outer.py'],'outer')
    run(['checks/binary.py'],'binary')
    run(['checks/retained.py'],'retained')
    run(['checks/frontier.py'],'frontier')
    run(['guest/check_energy.py'])
    run(['guest/check_split.py'])
    run(['guest/check_readings.py'])
    run(['guest/check_nodes.py'])
    run(['guest/check_signs.py'])
    run(['guest/check_jets.py'])
    run(['checks/shells.py'],'shells')
    run(['checks/variance.py'],'variance')
    run(['checks/phase.py'],'phase')
    run(['guest/check_resonance.py'])
    run(['checks/currents.py'],'currents')
    run(['checks/paired.py'],'paired')
    run(['checks/shear.py'],'shear')
    run(['checks/lattice.py'],'lattice')
    run(['checks/timing.py'],'timing')
    run(['guest/check_edge.py'])
    run(['guest/check_pair_norms.py'])
    run(['guest/check_visits.py'])
    run(['checks/visits.py'],'visits')
    run(['checks/visit_clock.py'],'visit_clock')
    run(['guest/check_loops.py'])
    run(['guest/check_polar.py'],'polar')
    run(['guest/check_chains.py'],'chains')
    run(['checks/gaussian_chains.py'])
    run(['guest/check_packing.py'],'packing')
    run(['checks/profiles.py'],'profiles')
    run(['guest/check_window.py'],'window')
    run(['checks/window_clock.py'],'window_clock')
    run(['guest/check_density.py'],'density_guest')
    run(['checks/density.py'],'density')
    run(['checks/gap_cost.py'],'gap_cost')
    run(['guest/check_range.py'],'range_guest')
    run(['guest/check_pressure.py'],'pressure_guest')
    run(['checks/flat_ratio.py'],'flat_ratio')
    run(['guest/check_radiation.py'],'radiation_guest')
    run(['checks/rad_thresholds.py'],'rad_thresholds')
    run(['checks/rad_samples.py'],'rad_samples')
    run(['checks/rad_table.py'])
    run(['guest/check_bands.py'],'bands_guest')
    run(['guest/check_transfer.py'],'transfer_guest')
    run(['checks/spectral_values.py'],'spectral_values')
    run(['checks/spectral_table.py'])
    run(['checks/concentration.py'],'concentration')
    run(['checks/ward_table.py'])
    run(['guest/check_spin.py'],'spin_guest')
    run(['checks/collective.py'],'collective')
    run(['checks/phase_table.py'])
    run(['checks/response.py'],'response')
    run(['guest/check_flux.py'],'flux_guest')
    run(['checks/flux_table.py'])
    run(['checks/cyl_spectrum.py'],'cyl_spectrum')
    run(['checks/cyl_limits.py'],'cyl_limits')
    run(['checks/cyl_cap.py'],'cyl_cap')
    run(['guest/check_cylinder.py'],'cylinder_guest')
    run(['checks/cyl_table.py'])
    run(['checks/drive_values.py'],'drive_values')
    run(['guest/check_drives.py'],'drives_guest')
    run(['checks/drive_table.py'])
    run(['checks/timing_values.py'],'timing_values')
    run(['guest/check_timing.py'],'timing_guest')
    run(['checks/timing_table.py'])
    run(['checks/rings_values.py'],'rings_values')
    run(['guest/check_rings.py'],'rings_guest')
    run(['checks/rings_table.py'])
    run(['checks/motion_values.py'],'motion_values')
    run(['guest/check_motion.py'],'motion_guest')
    run(['guest/q17/replay.py'])
    run(['guest/q18/replay.py'])
    run(['guest/q19/replay.py'])
    run(['guest/q20/replay.py'])
    run(['guest/q21/replay.py'])
    run(['guest/q22/replay.py'])
    run(['guest/q23/replay.py'])
    run(['guest/q24/replay.py'])
    run(['guest/q25/replay.py'])
    run(['checks/cross_residual.py'],'cross_residual')
    run(['checks/solder_tuning.py'])
    run(['checks/gap_tables.py'])
    run(['checks/polar_axes.py'])
    run(['checks/field_return.py'],'field_return')
    run(['checks/wick_shells.py'],'wick_shells')
    run(['checks/volume.py'],'volume')
    run(['checks/edge_state.py'],'edge_state')
    run(['checks/tags.py'],'tags')
    if a.delft:run(['checks/delft.py',str(a.delft.resolve())],'delft')
    else:print('SKIP Delft raw rows. Pass --delft for that comparison.')
    print('PASS selected checks, including serial interpretation. No fresh guest in this step.')
if __name__=='__main__':main()
