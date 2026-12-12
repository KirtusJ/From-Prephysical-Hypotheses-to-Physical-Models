"""Partial-trace control for the antecedent phase-record model (three fragments)."""
import numpy as np

d, m = 3, 3
omega = np.exp(2j*np.pi/d)
branches = []
for k in range(d):
    # Reference, system, then three copies of the trit key.
    ket = np.zeros((d,)*(2+m), dtype=complex)
    for j in range(d):
        ket[(j, j, k, k, k)] = omega**(j == k) / np.sqrt(d)
    branches.append(ket)
coherent = sum(branches)/np.sqrt(d)


def reduced(ket, kept):
    matrix = ket.reshape(d**(2+kept), -1)
    return matrix @ matrix.conj().T


for kept in range(m):
    classical = sum(reduced(x, kept) for x in branches)/d
    quantum = reduced(coherent, kept)
    error = np.linalg.norm(quantum-classical)
    assert error < 1e-12
    print(f"{kept} accessible fragments: reduced state error {error:.3g}")

computational = np.diag([int(j == k) for j in range(d) for k in range(d)])
shift = np.roll(np.eye(d), 1, axis=0)
joint_shift = np.kron(shift, shift)
fourier = (np.eye(d*d)+joint_shift+joint_shift@joint_shift)/d
for label, inputs in (("phase", [coherent]), ("classical", branches)):
    rho = sum(reduced(x, 1) for x in inputs)/len(inputs)
    inverse = np.diag([omega**(-int(j == k)) for r in range(d)
                       for j in range(d) for k in range(d)])
    corrected = inverse @ rho @ inverse.conj().T
    rs = np.trace(corrected.reshape(d*d,d,d*d,d), axis1=1,axis2=3)
    scores = [np.trace(effect@rs).real for effect in (computational, fourier)]
    assert np.allclose(scores, [1,1])
    print(label, "reference-system W after same one-fragment recovery", sum(scores))

    # All fragments retained. Undo the original equality phase with the first key.
    resource = np.zeros((d**m, d**m), dtype=complex)
    for ket in inputs:
        undone = ket.copy()
        for j in range(d):
            undone[:, j, j, :, :] *= omega.conjugate()
        matrix = undone.reshape(d*d,-1)
        resource += matrix.T @ matrix.conj() / len(inputs)
    equality = np.diag([int(i==j==k) for i in range(d) for j in range(d) for k in range(d)])
    shift_all = np.kron(joint_shift,shift)
    pass_sum = (np.eye(d**m)+shift_all+shift_all@shift_all)/d
    score = np.trace((equality+pass_sum) @ resource).real
    assert np.isclose(score, 2 if label=="phase" else 4/3)
    print(label, "all-fragment W after reversal",score)
