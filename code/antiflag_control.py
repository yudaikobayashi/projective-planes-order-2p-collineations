# Control for Step 4 of the proof of Theorem 7.2 (paper/main.tex): in PG(2,q), q even, U = norm-1 subgroup of F_{q^2}^* (order q+1) fixes the antiflag (0, line at infinity),
# is regular on the line at infinity and semiregular elsewhere.  Check the two-line Ho identity
#   sum_i c_ij c_ij' = q + q*delta_jj',  sum_i c_ij = q   (regular point orbits i, regular line orbits j).
import itertools
def field(k, poly):
    size = 1 << k
    def mul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            a <<= 1
            if a & size: a ^= poly
            b >>= 1
        return r
    return size, mul
def power(mul, a, e):
    r = 1
    while e:
        if e & 1: r = mul(r, a)
        a = mul(a, a); e >>= 1
    return r
def run(k2, poly):
    Q, mul = field(k2, poly); q = 1 << (k2 // 2)
    Fq = [x for x in range(Q) if power(mul, x, q) == x]
    U = [x for x in range(1, Q) if power(mul, x, q + 1) == 1]
    assert len(Fq) == q and len(U) == q + 1
    # regular point orbits (affine points != 0)
    orb = {}; reps = []
    for x in range(1, Q):
        if x not in orb:
            for u in U: orb[mul(u, x)] = len(reps)
            reps.append(x)
    assert len(reps) == q - 1
    # affine lines not through 0
    lines = set()
    for d in range(1, Q):
        for b in range(Q):
            l = frozenset(b ^ mul(d, t) for t in Fq)
            if 0 not in l: lines.add(l)
    assert len(lines) == q * q - 1
    lorb = {}; lreps = []
    for l in lines:
        if l not in lorb:
            for u in U: lorb[frozenset(mul(u, x) for x in l)] = len(lreps)
            lreps.append(l)
    assert len(lreps) == q - 1
    C = [[sum(1 for x in l if orb[x] == i) for i in range(q - 1)] for l in lreps]
    ok = all(sum(r) == q for r in C)
    for j, jj in itertools.product(range(q - 1), repeat=2):
        s = sum(a * b for a, b in zip(C[j], C[jj]))
        ok &= (s == q + (q if j == jj else 0))
    print("q =", q, "identity holds:", ok)
run(4, 0x13); run(8, 0x11B)
