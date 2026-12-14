"""Shared definitions written from STATEMENT.md alone. Vertices: ('L',x,a) line, ('T',w) tree (w a str over 01)."""
def succ(v, m):
    """Return list of (target, gain) for vertex v in D(m)."""
    if v[0] == 'T':
        return [(('T', v[1]+'0'), 1), (('T', v[1]+'1'), 1)]
    _, x, a = v
    left = ('L', x-1, -1) if x >= 2 else ('T', '')
    gr = gl = 1
    if m == '--' and a == -1: gl = -1
    elif m == '++' and a == +1: gr = -1
    elif m == 'allplus': pass          # negative control only (not in the statement)
    elif m not in ('--', '++'): raise ValueError(m)
    return [(('L', x+1, +1), gr), (left, gl)]
