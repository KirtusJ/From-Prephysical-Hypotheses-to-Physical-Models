"""CONTROL (answered before anything else).
F = (I + (X(x)Z + Z(x)X)/2)/4 on two qubits. Exact sympy rationals.
Outputs: eigenvalues of F (with multiplicity) and of its partial transpose on B; smallest PT eigenvalue.
"""
import sympy as sp
from sympy.physics.quantum import TensorProduct as TP
I2=sp.eye(2); X=sp.Matrix([[0,1],[1,0]]); Z=sp.Matrix([[1,0],[0,-1]])
F=(TP(I2,I2)+(TP(X,Z)+TP(Z,X))/2)/4
def pt(M):  # partial transpose on second qubit
    R=sp.zeros(4,4)
    for a in range(2):
        for b in range(2):
            for c in range(2):
                for d in range(2):
                    R[2*a+d,2*c+b]=M[2*a+b,2*c+d]
    return R
ev=F.eigenvals(); evpt=pt(F).eigenvals()
print("F eigenvalues {value: multiplicity}:",ev)
print("PT(F) eigenvalues:",evpt)
print("min eigenvalue PT(F):",min(evpt.keys()))
print("PT(F)==F:",pt(F)==F, " trace:",F.trace())
