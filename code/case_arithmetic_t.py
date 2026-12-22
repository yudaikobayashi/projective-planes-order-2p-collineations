# Arithmetic of the cases (beta1), (beta2), (beta3) of the proof of Theorem 7.2 (paper/main.tex) for primes 5 <= p < 20000.
from sympy import primerange, factorint, isprime
def ppow(x):
    f = factorint(x)
    return list(f.items())[0] if len(f) == 1 else None
b1 = []; b3 = []; b2 = []
for p in primerange(5, 20000):
    x = ppow(p*p + p + 1)
    if x and x[0] not in (2, p): b1.append((p, x))
    x = ppow(2*p + 1)
    if x: b3.append((p, x))
# (beta2): p = (r^o - 1)/(r^u - 1), u | o, k = o/u >= 2
for r in primerange(3, 200):
    for u in range(1, 12):
        for k in range(2, 12):
            p = (r**(u*k) - 1) // (r**u - 1)
            if p < 10**12 and p >= 5 and isprime(p) and p != r:
                v = 4*p*p + 2*p + 1
                # is p = m^2+m+1 ?
                m = int(((4*p - 3) ** 0.5 - 1) / 2); sub = any(mm*mm+mm+1 == p for mm in (m-1, m, m+1))
                b2.append((p, r, u, u*k, v % r, sub))
print("(beta1) p^2+p+1 prime power:", b1[:12], "... count", len(b1))
print("(beta3) 2p+1 prime power:", b3[:12], "... count", len(b3))
print("(beta2) p,r,u,o, v mod r, p=m^2+m+1?:")
for t in b2: print("  ", t)
print("(beta2) with r | v and r != 7:", [t for t in b2 if t[4] == 0 and t[1] != 7])
