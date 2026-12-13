"""Fast rational quadratic-form invariants for diagonal forms with integer entries.
Entries are reduced to squarefree classes (sign, frozenset(primes)); Hasse invariant at each prime q is computed
from the local square classes (4 classes for odd q, 8 for q = 2, 2 at infinity), so cost is O(N) per prime."""
from collections import Counter
from fractions import Fraction

_fc = {}
def factor(n):
    n = abs(n)
    if n in _fc: return _fc[n]
    m, fs, d = n, {}, 2
    while d * d <= m:
        while m % d == 0: fs[d] = fs.get(d, 0) + 1; m //= d
        d += 1
    if m > 1: fs[m] = fs.get(m, 0) + 1
    _fc[n] = fs
    return fs

def cls(x):
    x = Fraction(x)
    s = -1 if x < 0 else 1
    pr = set()
    for part in (x.numerator, x.denominator):
        for q, e in factor(part).items():
            if e % 2: pr ^= {q}
    return (s, frozenset(pr))

def mulc(a, b): return (a[0] * b[0], a[1] ^ b[1])

def disc(diag):
    d = (1, frozenset())
    for a in diag: d = mulc(d, a)
    return d

_lg = {}
def leg(r, q):
    k = (r % q, q)
    if k not in _lg: _lg[k] = 1 if pow(r % q, (q - 1) // 2, q) == 1 else -1
    return _lg[k]

def local(a, q):
    s, pr = a
    if q == 0: return s
    al = 1 if q in pr else 0
    if q == 2:
        u = s
        for r in pr:
            if r != 2: u = (u * r) % 8
        return (al, u % 8)
    e = leg(-1, q) if s < 0 else 1
    for r in pr:
        if r != q: e *= leg(r, q)
    return (al, e)

def hil_local(x, y, q):
    if q == 0: return -1 if (x < 0 and y < 0) else 1
    (al, u), (be, w) = x, y
    if q == 2:
        eps = lambda t: ((t - 1) // 2) % 2
        om = lambda t: ((t * t - 1) // 8) % 2
        return (-1) ** ((eps(u) * eps(w) + al * om(w) + be * om(u)) % 2)
    r = (-1) ** ((al * be * ((q - 1) // 2)) % 2)
    if be: r *= u
    if al: r *= w
    return r

def hasse(diag, q):
    C = Counter(local(a, q) for a in diag); keys = list(C); r = 1
    for i, a in enumerate(keys):
        m = C[a]
        if (m * (m - 1) // 2) % 2: r *= hil_local(a, a, q)
        for b in keys[i + 1:]:
            if (m * C[b]) % 2: r *= hil_local(a, b, q)
    return r

def equivalent(d1, d2):
    """d1, d2: lists of classes, same length. Q-isometric?"""
    if len(d1) != len(d2) or disc(d1) != disc(d2): return False
    if sum(1 for a in d1 if a[0] < 0) != sum(1 for a in d2 if a[0] < 0): return False
    ps = {2}
    for a in set(d1) | set(d2): ps |= a[1]
    return all(hasse(d1, q) == hasse(d2, q) for q in sorted(ps))
