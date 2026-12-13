"""Compile each record into CNOT, X and Toffoli writes; run the resulting graph."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product

from check_walk import Walk


def primitive_gates(d):
    # Targets: path bit 0, two U bits, the 2d V bits, then the records.
    for i in range(4**d):
        record = 3+2*d+i
        changes = []
        for j in range(d):
            a, b = (i >> (2*j)) & 1, (i >> (2*j+1)) & 1
            low, high = 3+2*j, 4+2*j
            # Multiply (a+b*t)(v0+v1*t) with t^2=t+1.
            for take, control, target in ((a,low,1),(b,high,1),(b,low,2),(a^b,high,2)):
                if take:
                    changes.append((target,(control,)))
        yield from changes
        yield 1,()
        yield 2,()
        yield record,(1,2)
        yield 2,()
        yield 1,()
        yield from reversed(changes)
        yield record,(0,)


def toggle(gate,vertex):
    target,controls = gate
    if all(vertex & (1<<c) for c in controls):
        return vertex ^ (1<<target)
    return vertex


def serial_test(d):
    graph=Walk(d,"walsh")
    gates=list(primitive_gates(d))
    assert len(gates) == graph.n*(6+4*d) and len(gates)%2==0
    for b,seed in product((0,1),range(4*graph.n)):
        # Dirty record blanks must XOR the result, and the seed must be restored.
        for word in (0,graph.word_mask//3,graph.word_mask):
            old=b | (seed<<1) | (word<<graph.record_offset)
            current=old
            for gate in gates:
                current=toggle(gate,current)
            assert current == graph.permute(graph.seed_bits,old)
    return graph,gates


def serial_edges(d):
    graph,gates=serial_test(d)
    dummy=1<<graph.bits
    half=0
    # The dummy Hadamard commutes with every classical gate. At even serial
    # ticks its square amplitude is concentrated in the original blank.
    # Keep all positive-count zero-amplitude vertices to compare count marginals.
    values={0:(1,1)}
    def advance(edges):
        nonlocal values,half
        following=defaultdict(lambda:[0,0])
        for v,(a,c) in values.items():
            for dest,sg in edges(v):
                following[dest][0]+=sg*a
                following[dest][1]+=c
        half+=1
        values=following
    for phase in range(graph.seed_bits+1):
        target=1<<graph.targets[phase]
        advance(lambda v: [((v&~target)|q, -1 if q and v&target else 1) for q in (0,target)])
    for gate in gates:
        advance(lambda v: [(toggle(gate,(v&~dummy)|q),-1 if q and v&dummy else 1) for q in (0,dummy)])
    for phase in range(graph.seed_bits+1,len(graph.targets)):
        advance(lambda v: graph.edges(phase,v))
    short,den=graph.evolve(0,range(len(graph.targets)))
    slow_square=Counter()
    slow_count=Counter()
    for v,(a,c) in values.items():
        assert not (a and v&dummy)
        slow_square[v&~dummy]+=Fraction(a*a,1<<half)
        slow_count[v&~dummy]+=Fraction(c,1<<half)
    assert slow_square == {v:Fraction(a*a,den) for v,(a,c) in short.items()}
    assert slow_count == {v:Fraction(c,den) for v,(a,c) in short.items()}
    print(f"d={d}: {len(gates)} elementary writes, {half} graph ticks; complete end laws agree.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    for d in (1,2):
        serial_edges(d)
