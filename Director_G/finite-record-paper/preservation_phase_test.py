"""Check the marked-gradient coefficient at the first nonzero flux row."""
from collections import defaultdict
from itertools import product

def check(t, j):
    i = t-j
    site = i-j
    marker = i-1
    degree = j*(i-1)
    distinguished = (1,)*(i-1) + (-1,)*j + (1,)
    buckets = defaultdict(list)
    for word in product((-1,1), repeat=t):
        if sum(word) != site or word[-1] != 1:
            continue
        x = area = visits = 0
        for move in word:
            area += x
            visits += x == marker
            x += move
        assert visits == int(word == distinguished)
        last_left = max(k for k,s in enumerate(word,1) if s == -1)
        sign = (-1)**sum(a==b==-1 for a,b in zip(word,word[1:]))
        buckets[last_left-j].append((area,sign))
    top = max(a for a,s in buckets[i-1])
    # Any nonempty subset of the other classes may differ from the marked tag.
    for mask in range(1,1<<(i-1)):
        coeff = defaultdict(int)
        for row in range(i-1):
            if mask >> row & 1:
                for area, sign in buckets[row]:
                    assert (top-area)%2 == 0
                    k = (top-area)//2
                    assert 1 <= k <= degree
                    coeff[k] += sign
        assert abs(coeff[max(coeff)]) == 1
    return (1<<(i-1))-1

if __name__ == '__main__':
    print(sum(check(t,j) for t in range(3,13) for j in range(1,t-1)),
          'nonempty tag-separation patterns checked for horizons 3 through 12')
