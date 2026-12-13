"""Elation of prime order p in a plane of order n = k p: compare necessary conditions, n <= 100.
 BR   : Bruck-Ryser (n = 1,2 mod 4 => n sum of two squares).
 HUG  : Hughes rational conditions for sigma (f = n+1 fixed points, m = n^2/p orbits): (e0) quadratic, (e1) Hermitian.
 STDQ : quotient STD_p[n; k] must satisfy F ~ nF over Q, F = (sum-zero form on Q^k)^{+n} (Remark 2.1 of the paper).
 HAD  : k = 2 => Hadamard matrix of order n = 2p (integral, mod 4).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import idle
from fractions import Fraction
import fastq as fq
from hasse import factor, hilbert, sqfree_int, trivial_component, order_mod

def is_prime(x): return x > 1 and all(x % d for d in range(2, int(x**0.5) + 1))

def sum2sq(n):
    return all(e % 2 == 0 for q, e in factor(n).items() if q % 4 == 3)

def br_ok(n):
    return n % 4 in (0, 3) or sum2sq(n)

def e1_ok(n, p, m):
    """Hermitian component; p | n allowed: the only ramified place of K/K+ is above p, fixed by Hilbert reciprocity."""
    if p == 2:
        if m % 2 and sqfree_int(n) != 1: return False
        return all(hilbert(n, -1, q) ** (m * (m - 1) // 2 % 2) == 1 for q in [0] + sorted(set(factor(n)) | {2}))
    if m % 2 == 0: return True
    for q, e in factor(n).items():
        if q == p: continue
        if order_mod(q, p) % 2 == 0 and e % 2: return False
    return True

def e0_ok(n, p, f):
    v = n * n + n + 1; m = (v - f) // p
    w = [1] * f + [p] * m
    d1 = [fq.cls(x) for x in w]
    d2 = []; W = 0
    for x in w:
        d2.append(fq.cls(Fraction(n * x * (n + W + x), n + W))); W += x
    return fq.equivalent(d1, d2), m

def hughes_ok(n, p):
    ok0, m = e0_ok(n, p, n + 1)
    return ok0 and e1_ok(n, p, m)

def selftest():
    # cross-check e0_ok against hasse.trivial_component on small cases
    for n, p, f in [(4,2,5),(9,3,10),(6,3,7),(10,5,11),(4,7,0),(9,5,1),(4,3,3),(4,3,6),(6,2,7)]:
        v = n*n+n+1
        if (v-f) % p: continue
        ok0, bad, m = trivial_component(n, p, f)
        assert (ok0 and not bad) == e0_ok(n, p, f)[0], (n, p, f)
    print("selftest e0 vs hasse.trivial_component: ok")

def stdq_ok(lam, g):
    """STD_lam[lam*g; g]: F ~ KF over Q, K = lam*g."""
    K = lam * g
    F = [fq.cls(i * (i + 1)) for i in range(1, g)] * K
    KF = [fq.cls(K * i * (i + 1)) for i in range(1, g)] * K
    return fq.equivalent(F, KF)

def had_ok(n, k):
    return not (k == 2 and n > 2 and n % 4 != 0)

if __name__ == "__main__":
    selftest()
    print("== positive controls: PG(2,q) elation x -> x+z (all must pass) ==")
    for q in (4, 8, 9, 16, 25, 27, 32, 49, 64, 81):
        p = min(factor(q)); k = q // p
        print(f"q={q:3d} p={p} k={k}: BR {br_ok(q)} HUG {hughes_ok(q,p)} STDQ {stdq_ok(p,k)} HAD {had_ok(q,k)}")
    print("== controls for STDQ ==")
    for lam, g in [(3,2),(5,3),(3,5),(3,7),(2,2),(4,2),(3,3),(3,4),(3,6)]:
        print(f"STD_{lam}[{lam*g};{g}] rational: {stdq_ok(lam,g)}")
    print("== table n <= 100, p prime, p | n, k = n/p >= 2 ==")
    print("n p k | BR HUG STDQ HAD | killed-by (BR-surviving n only)")
    for n in range(2, 101):
        for p in sorted(factor(n)):
            k = n // p
            if k < 2: continue
            b, h, s, d = br_ok(n), hughes_ok(n, p), stdq_ok(p, k), had_ok(n, k)
            tag = "" if b else "  (BR)"
            kill = [x for x, ok in (("HUG", h), ("STDQ", s), ("HAD", d)) if not ok]
            if b or kill:
                print(f"{n:3d} {p:2d} {k:2d} | {int(b)} {int(h)} {int(s)} {int(d)} | {','.join(kill) or '-'}{tag}")
