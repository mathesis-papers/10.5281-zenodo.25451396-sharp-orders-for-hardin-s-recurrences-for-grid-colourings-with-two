"""Exact generating functions for OEIS A229606, widths 1 through 7."""
from collections import Counter
from itertools import product
from sympy import Matrix, Poly, symbols, ZZ

z = symbols("z")


def canonical(row):
    d = {}
    return tuple(d.setdefault(c, len(d)) for c in row)


def transfer(k):
    rows = list(product(range(3), repeat=k))
    h = {s: sum(x == y for x, y in zip(s, s[1:])) for s in rows}
    rows = [s for s in rows if h[s] <= 2]
    reps = sorted({canonical(s) for s in rows}, key=lambda s: (h[s], s))
    index = {s: i for i, s in enumerate(reps)}
    target = {s: index[canonical(s)] for s in rows}
    edges = []
    for r in reps:
        counts = Counter()
        for s in rows:
            d = h[s] + sum(x == y for x, y in zip(r, s))
            if d <= 2:
                counts[target[s], d] += 1
        edges.append(counts)
    v = [[0]*3 for _ in reps]
    for s in rows:
        v[target[s]][h[s]] += 1
    m = sum(h[r] == 0 for r in reps)
    B = Matrix(m, m, lambda i, j: edges[i][j, 0])
    proper = reps[:m]
    reflection = [index[canonical(r[::-1])] for r in proper]
    assert B == B.T
    return v, edges, B, reflection


def coefficients(k, v, edges, count):
    result = []
    for n in range(1, count + 1):
        labelled = sum(a[2] for a in v)
        constant = int(2*n*k - n - k == 2)
        assert (labelled + 3*constant) % 6 == 0
        result.append((labelled + 3*constant)//6)
        w = [[0]*3 for _ in v]
        for a, row in zip(v, edges):
            for (j, d), mult in row.items():
                for b in range(3-d):
                    w[j][b+d] += a[b]*mult
        v = w
    return result


def polynomial(a):
    return Poly.from_list(a[::-1], z, domain=ZZ)


def reverse_at(poly, B, X):
    Y = X
    for j in range(1, poly.degree()+1):
        Y = B*Y + poly.nth(j)*X
    return Y


def solve(k, F, G):
    v, edges, B, reflection = transfer(k)
    x = Matrix.ones(B.rows, 1)
    E = Matrix.eye(B.rows)[:, [i for i in range(B.rows)]]
    E = E + E[:, reflection]
    assert reverse_at(F, B, x).is_zero_matrix
    assert (B*reverse_at(F*G, B, E)).is_zero_matrix
    X = [x]
    for _ in range(1, F.degree()):
        X.append(B*X[-1])
    assert Matrix.hstack(*X).rank() == F.degree()
    H = F**3 * G
    bound = H.degree()+2
    a = coefficients(k, v, edges, bound + 1)
    R = (polynomial(a)*H).rem(Poly(z**(bound+1), z, domain=ZZ))
    g = R.gcd(H)
    if g.nth(0) == -1:
        g = -g
    P, Q = R.exquo(g), H.exquo(g)
    assert Q.nth(0) == 1 and P.gcd(Q).degree() == 0
    assert P.degree()+1 >= Q.degree()
    assert Q == H
    return a, P, Q


if __name__ == "__main__":
    factors = [
        [1,-2], [1,-3], [1,-5,2], [1,-9,15,-6], [1,-16,65,-92,48,-8],
        [1,-30,291,-1278,2901,-3519,2152,-516],
        [1,-55,1109,-11330,67206,-247404,582440,-881876,846764,-499200,
         172400,-33152,3264,-128]]
    extra = {5: [1,1], 7: [1,5,-9,-16,9,11,-2,-2]}
    expected = [(3,6,-4), (3,5,-2), (6,7,8), (9,11,-128),
                (16,17,-3072), (21,23,-672302592), (46,47,201326592)]
    for k in range(1, 8):
        a, P, Q = solve(k, polynomial(factors[k-1]), polynomial(extra.get(k, [1])))
        assert (Q.degree(), P.degree()+1, P.LC()) == expected[k-1]
        assert len(a) == Q.degree()+3
        if k == 2:
            assert P == polynomial([0,6,-15,13,-2])
            assert a[2:5] == [39,202,925]
        if k == 3:
            assert P == polynomial([1,24,-108,74,137,-127,8])
        print(k, "heights", len(a), "order", Q.degree(),
              "last residual index", P.degree()+1, "value", P.LC())
        if k == 6:
            assert P.nth(21) == 8331600000
            print("residuals at 22,23", P.nth(21), P.nth(22))
