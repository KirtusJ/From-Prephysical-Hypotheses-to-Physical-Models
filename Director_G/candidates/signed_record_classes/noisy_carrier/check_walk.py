"""Propagate the signed graph and the edge-count walk from a sharp vertex."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, product


# GF(4) in coordinates (1,t), where t*t=t+1.
PRODUCT = ((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2))


@cache
def errors(d, seed):
    u = seed & 3
    v = seed >> 2
    word = 0
    for i in range(4**d):
        value = u
        for j in range(d):
            value ^= PRODUCT[(i >> (2*j)) & 3][(v >> (2*j)) & 3]
        if value == 0:
            word |= 1 << i
    return word


class Walk:
    def __init__(self, d, setting="translate", hidden_copy=False):
        if d < 1 or setting not in ("unchanged","translate","walsh"):
            raise ValueError("Invalid dimension or seed operation")
        self.d = d
        self.n = 4**d
        self.seed_bits = 2*d+2
        self.record_offset = self.seed_bits+1
        self.word_mask = (1 << self.n)-1
        self.copy_offset = self.record_offset+self.n
        self.bits = self.copy_offset + (2 if hidden_copy else 0)
        self.setting = setting
        self.hidden_copy = hidden_copy
        # Split the pointer, prepare U,V, process the seed twice, recombine.
        self.targets = [0, *range(1,self.seed_bits+1), 1, 1, 0]

    def permute(self, phase, vertex):
        branch = vertex & 1
        if phase == self.seed_bits:
            seed = (vertex >> 1) & ((1 << self.seed_bits)-1)
            word = errors(self.d,seed) ^ (self.word_mask if branch else 0)
            vertex ^= word << self.record_offset
            if self.hidden_copy:
                vertex ^= (seed & 3) << self.copy_offset
        if self.seed_bits < phase <= self.seed_bits+2 and branch:
            if self.setting == "walsh" and ((vertex >> 1) ^ (vertex >> 2)) & 1:
                vertex ^= 6
            if self.setting == "translate" and phase == self.seed_bits+2:
                vertex ^= 2
        return vertex

    def edges(self, phase, vertex):
        bit = 1 << self.targets[phase]
        return tuple((self.permute(phase, (vertex & ~bit) | val),
                      -1 if val and vertex & bit else 1) for val in (0,bit))

    def evolve(self, start, phases):
        values = {start:(1,1)}
        ticks = 0
        for phase in phases:
            following = defaultdict(lambda:[0,0])
            for vertex,(amplitude,walks) in values.items():
                for dest,sign in self.edges(phase,vertex):
                    following[dest][0] += sign*amplitude
                    following[dest][1] += walks
            values = following
            ticks += 1
            assert sum(a*a for a,_ in values.values()) == sum(c for _,c in values.values()) == 1 << ticks
        return values, 1 << ticks

    def record(self, vertex):
        return (vertex >> self.record_offset) & self.word_mask


def check_sharp(walk, branch):
    # Enter immediately after the pointer splitter with a sharp pointer.
    # The read follows the controlled writes and precedes all seed processing.
    values, denominator = walk.evolve(branch, range(1,walk.seed_bits+1))
    square, count = Counter(), Counter()
    for vertex,(a,c) in values.items():
        square[walk.record(vertex)] += a*a
        count[walk.record(vertex)] += c
    assert square == count and denominator == 4*walk.n
    errors_by_size = Counter()
    errors_by_bit = Counter()
    errors_by_pair = Counter()
    for w,weight in square.items():
        mismatches = w ^ (walk.word_mask if branch else 0)
        positions = [i for i in range(walk.n) if mismatches & (1<<i)]
        errors_by_size[len(positions)] += weight
        for i in positions:
            errors_by_bit[i] += weight
        for pair in combinations(positions,2):
            errors_by_pair[pair] += weight
    assert errors_by_size == {0:3,walk.n:1,walk.n//4:4*walk.n-4}
    assert all(4*errors_by_bit[i]==denominator for i in range(walk.n))
    assert all(16*errors_by_pair[i,j]==denominator for i,j in combinations(range(walk.n),2))
    return square


def check_read(d):
    n = 4**d
    for setting, factor in (("unchanged",0),("translate",2),("walsh",3)):
        for hidden in (False,True):
            w = Walk(d,setting,hidden)
            panels = [check_sharp(w,b) for b in (0,1)]
            assert set(panels[0]) & set(panels[1]) == {0,w.word_mask}
            for phase_bit in (0,1):
                values,den = w.evolve(phase_bit,range(len(w.targets)))
                signed_square = sum((-1 if v&1 else 1)*a*a for v,(a,c) in values.items())
                signed_count = sum((-1 if v&1 else 1)*c for v,(a,c) in values.items())
                expected = Fraction((0 if hidden else factor)*(-1)**phase_bit,4*n)
                assert Fraction(signed_square,den) == expected and signed_count == 0
    print(f"{n} marks: three seed settings and old-seed copy, two input signs, sharp singles and pairs passed.")


def check_structure(d=1):
    for setting in ("unchanged","translate","walsh"):
        walk=Walk(d,setting)
        size=1<<walk.bits
        period=len(walk.targets)
        for phase in range(period):
            incoming=defaultdict(list)
            for v in range(size):
                edges = walk.edges(phase,v)
                assert edges[0][0] != edges[1][0]
                for dest,sign in edges:
                    incoming[dest].append((v,sign))
            assert set(incoming) == set(range(size)) and all(len(q)==2 for q in incoming.values())
            dots = Counter()
            for ((v,a),(u,b)) in incoming.values():
                dots[v,u] += a*b
            assert not any(dots.values())
        frontier,seen=[(0,0)],{(0,0)}
        while frontier:
            phase,v = frontier.pop()
            for dest,_ in walk.edges(phase,v):
                new=((phase+1)%period,dest)
                if new not in seen:
                    frontier.append(new)
                    seen.add(new)
        print(f"Four marks, {setting}: {size*period} vertices, {len(seen)} in the sharp-start component.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O to execute the checks.")
    check_structure()
    for dimension in (1,2,3):
        check_read(dimension)
