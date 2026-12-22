# Brute force of the case equations of Steps 2-4 of the proof of Theorem 6.1 (paper/main.tex; n = 2p), all primes 5 <= p < PMAX, all odd primes r != p.
# For each solution we apply only the *elementary* filters used in the proof and print what survives,
# to see that every survivor is one of the families the proof treats by a separate argument.
from sympy import primerange, isprime, factorint
PMAX = 3000
def ppower(x):            # x = r^o, r odd prime -> (r,o) else None
    if x < 3: return None
    f = factorint(x)
    if len(f) == 1:
        (r,o), = f.items()
        if r != 2: return r,o
    return None
surv = {'iii':[], 'ii_u0':[], 'ii_u>=1':[], 'ib_u0':[], 'ib_u>=1':[], 'ia_u1=u2':[], 'ia_u1=0':[], 'ia_0<u1<u2':[]}
raw = {k:0 for k in surv}
for p in primerange(5, PMAX):
    n = 2*p; v = n*n+n+1
    # (iii)
    t = ppower(v)
    if t and t[0] != p: raw['iii'] += 1; surv['iii'].append((p,)+t)
    # (ii) r^o = p^2+1+p r^u : r^u | p^2+1
    t = ppower(p*p+p+1)
    if t: raw['ii_u0'] += 1; surv['ii_u0'].append((p,)+t)
    for r in factorint(p*p+1):
        if r == 2: continue
        X = r
        while (p*p+1) % X == 0:
            t = ppower(p*p+1+p*X)
            if t and t[0] == r:
                raw['ii_u>=1'] += 1
                N = t[0]**t[1]//X
                ok = (N == 3 or N <= 2*p+1) and X*X <= r**t[1] and v % r == 0
                if ok: surv['ii_u>=1'].append((p,r,t[1],X))
            X *= r
    # (i-b) r^o = 1+p(4 r^u - 2)
    t = ppower(2*p+1)
    if t:
        raw['ib_u0'] += 1
        if v % t[0] == 0: surv['ib_u0'].append((p,)+t)
    for r in factorint(2*p-1):
        X = r
        while (2*p-1) % X == 0:
            t = ppower(1+p*(4*X-2))
            if t and t[0] == r:
                raw['ib_u>=1'] += 1
                N = r**t[1]//X
                if (N == 3 or N <= 2*p+1) and v % r == 0: surv['ib_u>=1'].append((p,r,t[1],X))
            X *= r
    # (i-a) r^o = 1 + p(r^u1 + r^u2 - 2), u1 <= u2, u2 >= 1.  r | v necessary (Fix(V) empty); also r | 1 - 2p + p r^u1 when u1>=1 etc.
    for r in factorint(v):
        if r in (2,p): continue
        # bound: r^o <= ? orbit N2 = r^(o-u2) must be 3 or <= 2p+1 and (u1>=1) N1 too; so r^(o-u2) <= 2p+1 and
        # r^o = 1+p(r^u1+r^u2-2) <= 1+2p r^u2  -> consistent; enumerate u2 with r^u2 <= (2p+1)^2 * something: use r^o <= (2p+1) r^u2 and
        # r^u2 * r^u2' ... we simply enumerate u1<=u2 with r^u2 <= 10^18
        X2 = r; u2 = 1
        while X2 < 10**14:
            X1 = 1; u1 = 0
            while u1 <= u2:
                val = 1 + p*(X1+X2-2)
                t = ppower(val)
                if t and t[0] == r:
                    key = 'ia_u1=0' if u1 == 0 else ('ia_u1=u2' if u1 == u2 else 'ia_0<u1<u2')
                    raw[key] += 1
                    N2 = val//X2; N1 = val//X1
                    ok = (N2 == 3 or N2 <= 2*p+1) and (u1 == 0 or N1 == 3 or N1 <= 2*p+1)
                    if ok: surv[key].append((p,r,t[1],u1,u2))
                X1 *= r; u1 += 1
            X2 *= r; u2 += 1
for k in surv:
    print(k, 'raw solutions:', raw[k], ' survivors of elementary filters (r|v, Lemma 5.5, X^2<=r^o):', len(surv[k]), surv[k][:12])
# ord_p(2) list of section 0
from sympy import n_order
print('p = 1 mod 8, ord_p(2) even, p<300:', [p for p in primerange(3,300) if p%8==1 and n_order(2,p)%2==0])
print('p = 5 mod 8 all even:', all(n_order(2,p)%2==0 for p in primerange(3,5000) if p%8==5))
# (ii) u>=1 final equation: X^2 - pX - (p^2+1) = 0
import math
print('5p^2+4 square for prime p<10^6:', [p for p in primerange(2,10**6) if math.isqrt(5*p*p+4)**2 == 5*p*p+4])
# Step 3: p = m^2+m+1, check m^4 < 2m^2+2m+2 only for m=1; (2p+1) does not divide 4p^2+p+1
print('Step3 m with m^4 < 2m^2+2m+2:', [m for m in range(1,100) if m**4 < 2*m*m+2*m+2])
print('Step3 (2p+1) | 4p^2+p+1 for p<10^5:', [p for p in range(2,10**5) if (4*p*p+p+1) % (2*p+1) == 0])
# (i-a) u1=0 family: p = (7^o-1)/(7^u-1) prime
print('(i-a) u1=0 family primes p=(7^o-1)/(7^u-1):', [(o,u,(7**o-1)//(7**u-1)) for o in range(2,40) for u in range(1,o) if o%u==0 and isprime((7**o-1)//(7**u-1))])
print('(i-a) u1=u2 family primes p=(3^u+1)/2:', [(u,(3**u+1)//2) for u in range(2,70) if isprime((3**u+1)//2)])
