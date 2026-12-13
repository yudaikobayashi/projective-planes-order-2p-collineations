"""Small finite fields GF(q) and PG(2,q) (points/lines as normalized triples)."""
import itertools

IRRED = {4: (2, [1, 1, 1]), 8: (2, [1, 1, 0, 1]), 9: (3, [1, 0, 1]), 16: (2, [1, 1, 0, 0, 1]),
         25: (5, [2, 0, 1]), 27: (3, [1, 2, 0, 1])}   # coefficients low->high, monic


class GF:
    def __init__(self, q):
        self.q = q
        if q in IRRED:
            p, poly = IRRED[q]
            e = len(poly) - 1
        else:
            p, poly, e = q, None, 1
        self.p, self.e = p, e
        # elements = tuples of e coefficients, encoded as ints base p
        self.add = [[0] * q for _ in range(q)]
        self.mul = [[0] * q for _ in range(q)]
        def dec(a):
            return [(a // p ** i) % p for i in range(e)]
        def enc(v):
            return sum(c * p ** i for i, c in enumerate(v))
        for a in range(q):
            for b in range(q):
                va, vb = dec(a), dec(b)
                self.add[a][b] = enc([(x + y) % p for x, y in zip(va, vb)])
                prod = [0] * (2 * e)
                for i in range(e):
                    for j in range(e):
                        prod[i + j] = (prod[i + j] + va[i] * vb[j]) % p
                if poly is not None:
                    for d in range(2 * e - 1, e - 1, -1):
                        c = prod[d]
                        if c:
                            for i in range(e + 1):
                                prod[d - e + i] = (prod[d - e + i] - c * poly[i]) % p
                self.mul[a][b] = enc(prod[:e])
        self.inv = [None] * q
        for a in range(1, q):
            for b in range(1, q):
                if self.mul[a][b] == 1:
                    self.inv[a] = b
        assert all(self.inv[a] is not None for a in range(1, q)), "not a field"


def pg2(F):
    q = F.q
    pts = []
    for x in range(q):
        for y in range(q):
            pts.append((x, y, 1))
    for x in range(q):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    idx = {p: i for i, p in enumerate(pts)}
    def norm(v):
        for c in reversed(v):
            if c:
                ic = F.inv[c]
                return tuple(F.mul[ic][t] for t in v)
        raise ValueError
    def dot(a, b):
        s = 0
        for x, y in zip(a, b):
            s = F.add[s][F.mul[x][y]]
        return s
    lines = [frozenset(idx[p] for p in pts if dot(l, p) == 0) for l in pts]
    return pts, idx, norm, lines


def apply(F, M, v):
    out = []
    for row in M:
        s = 0
        for a, b in zip(row, v):
            s = F.add[s][F.mul[a][b]]
        out.append(s)
    return tuple(out)
