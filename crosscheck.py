"""Exercise the nonsmooth case via exact vertex tests on rotated squares."""
from fractions import Fraction as F
from itertools import permutations, product

if not __debug__:
    raise SystemExit("Run without Python optimization.")


def square(ranks, n):
    # p1=(-1,0), p2=(1,0).  Use the same first variations as the paper.
    i, j, k = ranks
    t = F(1, 1000*n**5)
    s = t*4*n*k
    z = s/2
    cos, sin = (1-z*z)/(1+z*z), 2*z/(1+z*z)
    assert cos*cos + sin*sin == 1
    radius = (1+t*(1+F(1, 4*n))*(i+j))/(1-s)
    return t*(i-j), radius, cos, sin


def margin(source, target):
    x, size, a, b = source
    y, limit, c, d = target
    worst = F(0)
    for u,v in product((-1,1), repeat=2):
        # Transform each source corner to the target's local coordinates.
        X = x-y+size*(a*u-b*v)
        Y = size*(b*u+a*v)
        worst = max(worst, abs(c*X+d*Y), abs(c*Y-d*X))
    return limit-worst


def check(ranks):
    boxes = [square(r, len(ranks)) for r in ranks]
    yes = no = 0
    for i,j in permutations(range(len(ranks)), 2):
        gap = margin(boxes[i], boxes[j])
        if all(x < y for x,y in zip(ranks[i], ranks[j])):
            assert gap > 0
            yes += 1
        else:
            assert gap < 0
            no += 1
    return yes,no


if __name__ == '__main__':
    for m in (2,3,4):
        grid = list(product(range(m), repeat=3))
        orders = [sorted(grid, key=lambda p: (p[k], p)) for k in range(3)]
        ranks = [tuple(order.index(p)+1 for order in orders) for p in grid]
        yes, no = check(ranks)
        assert yes == (m*(m+1)//2)**3 - m**3
        print(f'[{m}]^3: {yes} strict inclusions, {no} exclusions')
