"""Checks for Lemma 3 and Theorem 4 of the paper (planes of order n = 2p).

1. Hughes' equation for a collineation of order p of a plane of order 2p that fixes
   p+1 points (all on one line): x^2 = 2p y^2 + p* z^2, p* = (-1)^((p-1)/2) p.
   Hilbert-symbol prediction: a non-trivial integral solution exists iff (2/p) = 1,
   i.e. p = +-1 (mod 8). Checked by a search for small solutions.
2. Positive control in PG(2,q), q = 3, 5: sigma = J_3 (a single Jordan block, fixes exactly
   one flag (P, L)). Centraliser C in PGL(3,q); its kernel K on L must consist of elations
   with axis L and centre P. (In PG(2,q) K is non-trivial; in a plane of order 2p it is
   trivial, which is where the proof of Theorem 4 uses n = 2p.)
usage: python -I hughes_check.py   (seconds; needs sympy and numpy)
"""
import itertools
import ctypes
try:
    ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x40)  # Idle
except Exception:
    pass
from sympy import legendre_symbol
from math import isqrt


def small_solution(p, B=400):
    ps = p if p % 4 == 1 else -p
    for y in range(0, B):
        for z in range(0, B):
            if y == 0 and z == 0: continue
            v = 2 * p * y * y + ps * z * z
            if v > 0 and isqrt(v) ** 2 == v: return (isqrt(v), y, z)
    return None

print("== 1 n = 2p, fixed points p+1: Hughes equation solvable?  (prediction: (2/p) = 1)")
for p in (5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97):
    pred = legendre_symbol(2, p) == 1
    sol = small_solution(p)
    print(" p=%d p%%8=%d pred=%s small_sol=%s" % (p, p % 8, pred, sol))
    if sol is not None: assert pred

def pc_centraliser(q):
    import numpy as np
    J = np.array([[1, 1, 0], [0, 1, 1], [0, 0, 1]])
    # points of PG(2,q) normalised (last nonzero coordinate = 1)
    def norm(v):
        for c in (2, 1, 0):
            if v[c] % q:
                inv = pow(int(v[c]), q - 2, q); return tuple(int(x) * inv % q for x in v)
    pts = sorted({norm(v) for v in itertools.product(range(q), repeat=3) if any(v)})
    idx = {p: i for i, p in enumerate(pts)}
    P = idx[norm((1, 0, 0))]
    onL = [i for i, p in enumerate(pts) if p[2] == 0]          # L: x3 = 0
    # all A with A J = J A (scalar lambda must be 1: J unipotent) ; brute force over q^9
    allA = np.array(list(itertools.product(range(q), repeat=9)), dtype=np.int64).reshape(-1, 3, 3)
    comm = ((allA @ J - J @ allA) % q == 0).all(axis=(1, 2))
    A = allA[comm]
    det = np.round(np.linalg.det(A)).astype(np.int64) % q
    A = A[det != 0]
    perms = set()
    for M in A:
        perms.add(tuple(idx[norm(M @ np.array(p))] for p in pts))
    C = list(perms)
    sig = tuple(idx[norm(J @ np.array(p))] for p in pts)
    assert sig in perms
    fixsig = [i for i in range(len(pts)) if sig[i] == i]
    K = [g for g in C if all(g[i] == i for i in onL)]
    ok = True
    for g in K:
        if g == tuple(range(len(pts))): continue
        fixed = [i for i in range(len(pts)) if g[i] == i]
        if sorted(fixed) != sorted(onL): ok = False              # must be a perspectivity w/o extra fixed point -> elation
        # centre P: every line through P fixed; check: g maps each point X to a point on line PX
        for X in range(len(pts)):
            a, b, c = pts[P], pts[X], pts[g[X]]
            d = (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])) % q
            if d: ok = False
    print(" q=%d |Fix sigma|=%d (P only) |C|=%d |K|=%d K=elations(axis L, centre P):%s |C/K|=%d"
          % (q, len(fixsig), len(C), len(K), ok, len(C) // len(K)))

print("== 2 positive control PG(2,q), sigma=J_3")
for q in (3, 5):
    pc_centraliser(q)

