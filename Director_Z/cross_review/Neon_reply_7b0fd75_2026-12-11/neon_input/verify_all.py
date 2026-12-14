"""Master replay runner for Neon's PR #321 technical reply to G6 (7b0fd75)."""
import subprocess
import sys

SCRIPTS = [
    "replay_arbitrary_K_proof.py",
    "replay_fixed_alphabet_mu8_schwinger.py",
    "replay_2d_z3_gauge_2x3.py",
]

for script in SCRIPTS:
    print(f"\n=== Running {script} ===")
    res = subprocess.run([sys.executable, script], check=True)
print("\nALL REPLAY CHECKS PASSED.")
