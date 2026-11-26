"""Small-prime direct check for the 12-node sieve without the signature index."""
from itertools import combinations
from math import prod


def count(p):
    base = (0, 1, 2, 3)
    blocks = [(tuple((s+k*d)%p for k in base)) for s in range(p)
              for d in range(1, (p+1)//2)]
    first = total = 0
    for b,c in combinations(blocks,2):
        nodes = base+b+c
        if len(set(nodes)) != 12:
            continue
        w = {x: pow(prod(x-f for f in nodes if f!=x), -1, p) for x in nodes}
        for z in [None,*range(4,p)]:
            coeff = {x: w[x]*(1 if z is None else x-z)%p for x in nodes}
            def cube(block):
                a,b,c,d = (coeff[x] for x in block)
                return (b*b-3*a*c)%p==0 and (c*c-3*b*d)%p==0
            if cube(base):
                first += 1
                total += int(cube(b) and cube(c))
    return first,total


if __name__ == "__main__":
    for p, expected in [(17,8),(19,22),(23,90)]:
        result = count(p)
        print(p, result)
        assert result == (expected,0)
