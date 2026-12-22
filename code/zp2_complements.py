# Theorem 1.6(d) of paper/main.tex: if S = Z_p x Z_p and the complement has order t > 1, then
# alpha = beta = 1 (mod 2t) for the odd alpha, beta with alpha^2 + beta^2 = 2p (signs suitably chosen),
# i.e. |alpha| = +-1 and |beta| = +-1 (mod t). Lists, for primes p < 3000 with ord_p(2) odd, the t | (p-1)_odd allowed. No sympy.
import sys
LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
def isprime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True
def ord2(p):
    k, x = 1, 2 % p
    while x != 1:
        x = x * 2 % p; k += 1
    return k
tot = surv = 0; none = []; npr = 0
for p in range(5, LIM):
    if not isprime(p) or p % 4 != 1 or ord2(p) % 2 == 0: continue
    npr += 1
    reps = [(a, b) for a in range(1, 2 * p, 2) for b in range(a, 2 * p, 2) if a * a + b * b == 2 * p]
    assert len(reps) == 1
    a, b = reps[0]
    m = p - 1
    while m % 2 == 0: m //= 2
    ts = [t for t in range(3, m + 1, 2) if m % t == 0]
    ok = [t for t in ts if a % t in (1, t - 1) and b % t in (1, t - 1)]
    # also brute-force t < sqrt(p) claim
    assert all(t * t < p for t in ok)
    tot += len(ts); surv += len(ok)
    if not ok: none.append(p)
    print(p, "ord", ord2(p), "alpha,beta =", (a, b), "t:", ts, "pass:", ok)
print("primes", npr, "pairs", tot, "pass", surv, "no t:", none)
