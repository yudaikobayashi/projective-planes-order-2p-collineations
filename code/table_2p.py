# Table of Section 9 (paper/main.tex): orders n = 2 (mod 4), 6 <= n <= 400, allowed by Bruck-Ryser,
# and what Theorems 1.6 / 1.7 give for G = Aut(plane) when p = n/2 is prime and p divides |G|.
from sympy import isprime, n_order, factorint

def sum_of_two_squares(n):
    return all(e % 2 == 0 for q, e in factorint(n).items() if q % 4 == 3)

def odd_part(m):
    while m % 2 == 0:
        m //= 2
    return m

for n in range(6, 402, 4):
    if not sum_of_two_squares(n):
        continue
    m = n // 2
    if isprime(m):
        p = m; o = n_order(2, p); t = odd_part(p - 1)
        if o % 2 == 0:
            print(f"n={n} = 2*{p}: ord_p(2)={o} even: Theorem 1.7, |G| divides {p}*{t}")
        else:
            print(f"n={n} = 2*{p}: ord_p(2)={o} odd: Theorem 1.6 only, |G| divides {p}*{t} or {p}^2*{t}^2")
    else:
        print(f"n={n} = 2*{m}: not twice a prime (only Lemma 3.2)")
