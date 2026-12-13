"""Rational (Hasse-Minkowski + Landherr) conditions for a projective plane of order n
admitting a collineation sigma of prime order p with f fixed points (= f fixed lines).

Q[C_p] = Q x Q(zeta_p).  The rational G-equivariant incidence problem N N^T = nI + J splits:
 (e0) trivial component: orbit matrix A, A^T D A = n D + w w^T, D = diag(1^f, p^m), w = (1^f, p^m), m = (v-f)/p.
      Solvable over Q  <=>  forms D and nD + ww^T are Q-isometric (Hasse-Minkowski).
 (e1) nontrivial component: free Q(zeta_p)-module of rank m on both sides, standard form = (1/p)Tr(h), h = I_m;
      need X in M_m(K) with X X^* = n I_m  <=>  Hermitian forms I_m, n I_m isometric over K/K+ (Landherr):
      same rank, signature (n>0 ok), det: n^m in N(K^*) .  m even: automatic.  m odd: n in N_{K/K+}(K^*).
The two together are equivalent to existence of a rational G-equivariant N (sum of components).
"""
import sys
from fractions import Fraction
from math import gcd

def factor(n):
    n = abs(n); fs = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            fs[d] = fs.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: fs[n] = fs.get(n, 0) + 1
    return fs

def sqfree_int(x):
    """squarefree integer representative of rational x (mod squares)"""
    x = Fraction(x)
    a = x.numerator * x.denominator
    s = -1 if a < 0 else 1
    r = 1
    for q, e in factor(a).items():
        if e % 2: r *= q
    return s * r

def legendre(a, q):
    a %= q
    if a == 0: return 0
    return 1 if pow(a, (q - 1) // 2, q) == 1 else -1

def hilbert(a, b, q):
    """Hilbert symbol (a,b)_q for nonzero rationals, q prime or 0 (= infinity)."""
    a = sqfree_int(a); b = sqfree_int(b)
    if q == 0:
        return -1 if (a < 0 and b < 0) else 1
    def split(x):
        e = 0
        while x % q == 0: x //= q; e += 1
        return e, x
    al, u = split(a); be, w = split(b)
    if q != 2:
        r = (-1) ** (al * be * ((q - 1) // 2) % 2)
        r *= legendre(u, q) ** be * legendre(w, q) ** al
        return r
    eps = lambda x: ((x - 1) // 2) % 2
    om = lambda x: ((x * x - 1) // 8) % 2
    e = eps(u) * eps(w) + al * om(w) + be * om(u)
    return (-1) ** (e % 2)

def diagonalize(M):
    """Rational symmetric matrix -> list of diagonal entries of an equivalent diagonal form."""
    M = [[Fraction(x) for x in row] for row in M]
    n = len(M); diag = []
    for k in range(n):
        piv = None
        for i in range(k, n):
            if M[i][i] != 0: piv = i; break
        if piv is None:
            for i in range(k, n):
                for j in range(i + 1, n):
                    if M[i][j] != 0:
                        # replace e_i by e_i + e_j
                        for c in range(n): M[i][c] += M[j][c]
                        for r in range(n): M[r][i] += M[r][j]
                        piv = i; break
                if piv is not None: break
        if piv is None:
            raise ValueError("degenerate")
        M[k], M[piv] = M[piv], M[k]
        for r in M: r[k], r[piv] = r[piv], r[k]
        d = M[k][k]; diag.append(d)
        for i in range(k + 1, n):
            c = M[i][k] / d
            if c:
                for j in range(k, n): M[i][j] -= c * M[k][j]
        for i in range(k + 1, n): M[k][i] = 0
        for i in range(k + 1, n): M[i][k] = 0
    return diag

def hasse(diag, q):
    # incremental: c(F + <b>) = c(F) (det F, b)
    c, d = 1, Fraction(1)
    for b in diag:
        c *= hilbert(d, b, q) if d != 1 else 1
        d *= b
    return c

def hasse_slow(diag, q):
    c = 1
    for i in range(len(diag)):
        for j in range(i + 1, len(diag)):
            c *= hilbert(diag[i], diag[j], q)
    return c

def relevant_primes(*diags):
    ps = {2}
    for dg in diags:
        for d in dg:
            ps |= set(factor(Fraction(d).numerator)) | set(factor(Fraction(d).denominator))
    ps.discard(1)
    return sorted(ps)

def trivial_component(n, p, f):
    v = n * n + n + 1
    assert (v - f) % p == 0
    m = (v - f) // p
    w = [1] * f + [p] * m
    D = w[:]
    t = len(w)
    # closed form: diag(a) + ww^T ~ <a_k (1+s_k)/(1+s_{k-1})>, s_k = sum_{i<=k} w_i^2/a_i; here a = nD = n w
    d2 = []; W = 0
    for k in range(t):
        d2.append(Fraction(n * w[k] * (n + W + w[k]), n + W)); W += w[k]
    if t <= 40:  # cross-check against exact diagonalization
        M = [[(n * D[i] if i == j else 0) + w[i] * w[j] for j in range(t)] for i in range(t)]
        d2x = diagonalize(M)
        for q in relevant_primes(d2, d2x):
            assert hasse(d2, q) == hasse(d2x, q) == hasse_slow(d2x, q), (n, p, f, q)
        assert sqfree_int(prod(d2) / prod(d2x)) == 1
    d1 = [Fraction(x) for x in D]
    ok_disc = sqfree_int(prod(d1) / prod(d2)) == 1
    ps = relevant_primes(d1, d2)
    bad = [q for q in ps if hasse(d1, q) != hasse(d2, q)]
    return ok_disc, bad, m

def prod(xs):
    r = Fraction(1)
    for x in xs: r *= x
    return r

def order_mod(q, p):
    k, x = 1, q % p
    while x != 1: x = x * q % p; k += 1
    return k

def hermitian_component(n, p, m):
    """m odd: n must be a norm from K=Q(zeta_p) to K+.  Hasse norm theorem: local conditions.
    Places of K+: inert-in-K primes above q (q != p) need even valuation of n; ramified prime over p handled
    by product formula (only one ramified finite place, infinite places: n > 0)."""
    if p == 2:  # K = Q, trivial involution: quadratic forms <1>^m vs <n>^m
        if m % 2 and sqfree_int(n) != 1: return False, "p=2 disc"
        bad = [q for q in [0] + sorted(set(factor(n)) | {2}) if hilbert(n, -1, q) ** (m * (m - 1) // 2 % 2) != 1]
        return (not bad), ("p=2 quad, bad " + str(bad) if bad else "p=2 quad ok")
    if m % 2 == 0: return True, "m even"
    reasons = []
    for q, e in factor(n).items():
        if q == p:
            return None, "p | n (not handled)"
        k = order_mod(q, p)
        selfconj = (k % 2 == 0)  # -1 in <q> mod p  <=> q-primes of K are self-conjugate (inert in K/K+)
        if selfconj and e % 2:
            reasons.append(q)
    return (len(reasons) == 0), ("fails at " + str(reasons) if reasons else "norm ok")

def check(n, p, f, label=""):
    ok0, bad, m = trivial_component(n, p, f)
    okh, why = hermitian_component(n, p, m)
    tot = ok0 and not bad and okh
    print(f"n={n:3d} p={p:3d} f={f:3d} m={m:3d} {label:22s} e0: disc {'ok' if ok0 else 'FAIL'}, Hasse bad at {bad};"
          f" e1: {why} -> {'PASS' if tot else 'FAIL'}")
    return tot

if __name__ == "__main__":
    print("== positive controls (planes exist) ==")
    check(4, 7, 0, "PG(2,4) Singer")
    check(4, 5, 1, "PG(2,4) antiflag")
    check(4, 3, 3, "PG(2,4) triangle")
    check(4, 3, 6, "PG(2,4) homology")
    check(9, 13, 0, "PG(2,9) Singer 13")
    check(9, 7, 0, "PG(2,9) Singer 7")
    check(9, 5, 1, "PG(2,9) antiflag")
    check(9, 2, 11, "PG(2,9) homology inv")
    check(9, 2, 13, "PG(2,9) Baer inv")
    check(16, 17, 1, "PG(2,16) antiflag")
    check(16, 13, 0, "PG(2,16) Singer13")
    check(25, 31, 0, "PG(2,25) Singer31")
    check(25, 7, 0, "PG(2,25) Singer7")
    print("== negative controls (Bruck-Ryser excluded n: every type must FAIL) ==")
    for n in (6, 14, 21, 22):
        v = n * n + n + 1
        for p in sorted(set(factor(v)) | {q for q in range(3, 2 * n + 3) if all(q % r for r in range(2, q))}):
            for f in range(0, v):
                if (v - f) % p == 0 and f in (0, 1, 2, 3, n + 2, n + 1, n * 1 + 2, 7, 13, 21, 31) and f < v:
                    r = check(n, p, f, "BR-excluded")
                    if r: print("   !!! PASS for BR-excluded n")
    print("== n = 18 ==")
    check(18, 5, 13, "sub PG(2,3)")
    check(18, 7, 0, "fixed-point-free")
    check(18, 19, 1, "antiflag")
