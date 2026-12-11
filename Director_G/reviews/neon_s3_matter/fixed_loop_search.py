"""Exhaustive amplitude oracle for M followed by a logical electric quarter turn."""
from itertools import product
import numpy as np
M = np.array([[1,-1j*np.sqrt(3)],[-1j*np.sqrt(3),1]])/2
states = np.array([[1,0]],complex)
for depth in range(1,10):
    after = states @ M.T
    states = np.concatenate([after*np.array([1,(-1j)**j]) for j in range(4)])
    fidelities = abs(states.sum(axis=1))**2/2
    i = int(np.argmax(fidelities))
    word = [(i//4**k)%4 for k in range(depth)]
    X = round((2*fidelities[i]-1)*2**depth/np.sqrt(3))
    print(depth,X,round(float(fidelities[i]),10),word)
