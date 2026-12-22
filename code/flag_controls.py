# (b) positive controls: sigma of order p fixing exactly one flag (P,L), normalising an abelian V with C_V(sigma)=1,
# in PG(2,q), q = p^e (n = s*p, s = n/p sigma-orbits on L minus P).
# Checks: (star) only sigma-invariant V-orbit is P^V; each other orbit meets each O_i at most once;
# analog of the case equation   |V| = (1+j p)^2 |V_P| - s p |V_L| + p * sum_{sigma-classes of orbits outside P^V} c^2 |stab|
# and reports what each step of the proof of Theorem 6.1 (paper/main.tex) "sees".
import random, itertools
from pg import *
random.seed(2)

def matpow(F, M, k):
    R = ((1,0,0),(0,1,0),(0,0,1))
    for _ in range(k): R = F.matmul(M, R)
    return R

def singer(pl):
    F = pl.F; q = pl.q; v = q*q+q+1
    while True:
        a,b,c = (random.randrange(q) for _ in range(3))
        if a == 0: continue
        C = ((0,0,a),(1,0,b),(0,1,c))          # multiplication by x on basis 1,x,x^2
        g = pl.perm(C)
        if porder(g) == v:
            e0 = (1,0,0)
            c1 = F.matvec(matpow(F, C, q), e0); c2 = F.matvec(matpow(F, C, 2*q), e0)
            S = tuple((e0[i], c1[i], c2[i]) for i in range(3))   # Frobenius x -> x^q
            return C, S

def analyse(name, pl, sig, Vgens, p):
    n = pl.q; s = n//p
    V = generate(Vgens)
    assert porder(sig) == p
    for g in Vgens:                                   # sigma normalises V
        assert compose(compose(sig,g),pinv(sig)) in V
    cent = [g for g in V if compose(sig,g)==compose(g,sig)]
    assert len(cent) == 1                             # C_V(sigma)=1
    fp = [i for i in range(pl.v) if sig[i]==i]
    sl = pl.lperm(sig); fl = [i for i in range(pl.v) if sl[i]==i]
    assert len(fp)==1 and len(fl)==1 and fp[0] in pl.lines[fl[0]]
    P = fp[0]; L = pl.lines[fl[0]]
    VP = sum(1 for g in V if g[P]==P)
    VL = sum(1 for g in V if all(g[i] in L for i in L))
    fixV = [i for i in range(pl.v) if all(g[i]==i for g in Vgens)]
    Vl = [pl.lperm(g) for g in Vgens]
    fixVl = [i for i in range(pl.v) if all(g[i]==i for g in Vl)]
    orbs = orbits(V, pl.v)
    PV = next(O for O in orbs if P in O)
    sigO = orbits([ppow(sig,k) for k in range(p)], pl.v)
    Ois = [O for O in sigO if O <= L and P not in O]
    assert len(Ois) == s
    j = sum(1 for O in Ois if O <= PV)
    assert len(PV & L) == 1 + j*p
    lhsI = 0; rest = {}
    for O in orbs:
        c = len(O & L); st = len(V)//len(O)
        lhsI += c*c*st
        img = frozenset(sig[i] for i in O)
        if O is not PV:
            assert img != O, 'sigma-invariant orbit other than P^V'      # (star)
            for Oi in Ois: assert len(O & Oi) <= 1
            if c: rest[(c,st)] = rest.get((c,st),0)+1
    assert lhsI == len(V) + n*VL                                          # identity (I)
    assert all(k % p == 0 for k in rest.values())
    S = sum(c*c*st*(k//p) for (c,st),k in rest.items())
    rhs = (1+j*p)**2*VP - s*p*VL + p*S
    assert rhs == len(V), (rhs, len(V))
    print(f'{name}: n={n} p={p} s={s} |V|={len(V)} V_P={VP} V_L={VL} |Fix(V)|: pts={len(fixV)} lines={len(fixVl)} j={j} '
          f'classes (c,|stab|):count = { {k: c//p for k,c in rest.items()} }  equation OK: {len(V)} = (1+{j}*{p})^2*{VP} - {s*p}*{VL} + {p}*{S}')

for q,p in ((3,3),(9,3)):
    pl = Plane(q); F = pl.F; m1 = F.neg[1]
    # A4 = 2^2 : 3  (signs, 3-cycle permutation matrix = one Jordan block in characteristic 3)
    sig = pl.perm(((0,0,1),(1,0,0),(0,1,0)))
    Vg = [pl.perm(((m1,0,0),(0,1,0),(0,0,1))), pl.perm(((1,0,0),(0,m1,0),(0,0,1)))]
    analyse(f'A4 in PGL(3,{q})', pl, sig, Vg, p)
    C, S = singer(pl); c = pl.perm(C); sg = pl.perm(S); v = pl.v
    assert compose(compose(sg,c),pinv(sg)) == ppow(c,q)
    for d in [d for d in range(2,v+1) if v % d == 0]:
        try: analyse(f'Z{d} < Singer, sigma=Frobenius, PG(2,{q})', pl, sg, [ppow(c, v//d)], p)
        except AssertionError as e: print('FAILED', d, e)
    if q == 9:
        # diagonal 2-groups / other abelian groups normalised by the 3-cycle: full diagonal torus mod scalars restricted
        w = 2 if False else None
        nz = range(1,q)
        tor = [pl.perm(((a,0,0),(0,b,0),(0,0,1))) for a in nz for b in nz]
        T = generate(tor)
        # sigma-invariant subgroups: exponent-d parts
        for d in (2,4,8):
            sub = [g for g in T if ppow(g,d)==tuple(range(pl.v))]
            analyse(f'torus[{d}] (order {len(sub)}) : 3 in PGL(3,9)', pl, sig, sub, p)
