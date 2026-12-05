"""Cross-check the four-site encoder against a walk with 15 independent edge bits."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory

sites = (-2, -1, 0, 1)
# One formal bit per non-tree edge. A physical schedule maps these bits linearly
# to three-bit masks. Two paths collide iff their difference maps to zero.
edges = {(t, x): 1 << (comb(t - 1, 2) + j)
         for t in range(2, 7) for j, x in enumerate(range(2-t, t, 2))}
assert len(set(edges.values())) == 15


def propagate(field):
    state = {(0, 1, 0): 1}
    for tick in range(1, 8):
        updated = Counter()
        for (x, incoming, tag), amplitude in state.items():
            value = -amplitude if x in field else amplitude
            updated[x + 1, 1, tag] += value
            mask = edges.get((tick, x - 1), 0)
            updated[x - 1, -1, tag ^ mask] += incoming * value
        state = updated
    cells = defaultdict(dict)
    for (x, rail, tag), amplitude in state.items():
        cells[x, rail][tag] = amplitude
    terms = Counter()
    for (x, rail), amplitudes in cells.items():
        for (a, u), (b, v) in combinations_with_replacement(amplitudes.items(), 2):
            terms[x, a ^ b] += u*v*(1 if a == b else 2)
    for k in range(8):
        terms[2*k-7, 0] -= comb(7, k)
    return terms


with TemporaryDirectory() as directory:
    sys.argv = ['w7_binary.py', str(Path(directory) / 'test.cnf'),
                ','.join(map(str, sites)), '--additive']
    encoder = runpy.run_path(str(Path(__file__).with_name('w7_binary.py')))

prefix_tags = []
for word in encoder['words']:
    tag = x = 0
    for tick, step in enumerate(word, 1):
        x += step
        if step == -1:
            tag ^= edges.get((tick, x), 0)
    prefix_tags.append(tag)

# Recover what each pair indicator actually compares from its CNF literals.
row = {var: index for index, colors in enumerate(encoder['labels']) for var in colors}
pair_difference = {}
for clause in encoder['clauses']:
    if len(clause) != 3:
        continue
    a, b, indicator = clause
    if -a in row and -b in row and row[-a] != row[-b] and indicator > 0:
        difference = prefix_tags[row[-a]] ^ prefix_tags[row[-b]]
        assert pair_difference.setdefault(indicator, difference) == difference

for setting in range(16):
    field = {x for j, x in enumerate(sites) if setting >> j & 1}
    field_mask = sum(1 << (x + 6) for x in field)
    encoded = Counter()
    for (x, frequency), terms in encoder['equations'].items():
        character = (-1) ** ((field_mask & frequency).bit_count() % 2)
        for term in terms:
            encoded[x, pair_difference[abs(term)]] += 2 * character * (1 if term > 0 else -1)
    direct = propagate(field)
    assert all(direct[key] == encoded[key] for key in direct.keys() | encoded.keys()), field
print('All 16 fields agree coefficient by coefficient at all eight sites.')

# Give all 42 physical edges of the first six ticks independent formal bits.
# Recover the tree offsets recursively, then verify telescoping for every path.
offset = {(0, 0): 0}
unit = {}
reduced = {}
for t in range(1, 7):
    for parent in range(1-t, t, 2):
        for move in (-1, 1):
            unit[t, parent, move] = 1 << len(unit)
    for x in range(-t, t+1, 2):
        tree_move = -1 if x == -t else 1
        parent = x - tree_move
        offset[t, x] = offset[t-1, parent] ^ unit[t, parent, tree_move]
    for parent in range(1-t, t, 2):
        for move in (-1, 1):
            x = parent + move
            delta = offset[t-1, parent] ^ unit[t, parent, move] ^ offset[t, x]
            if move == -1 and (t, x) in edges:
                reduced[edges[t, x]] = delta
            else:
                assert delta == 0

for word, canonical in zip(encoder['words'], prefix_tags):
    x = full = 0
    for t, move in enumerate(word, 1):
        full ^= unit[t, x, move]
        x += move
    translated = offset[6, x]
    for bit, delta in reduced.items():
        if canonical & bit:
            translated ^= delta
    assert translated == full
print('All 64 prefix identities hold over 42 independent physical edge masks.')
