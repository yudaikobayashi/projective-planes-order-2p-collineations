"""Positive controls in PG(2,q) for the k = 2 (two orbits per line) Hadamard-type matrices (Theorem 1.1 and the remark after its proof).
 E: elation group of order q/2 (q even), centre P=(1,0,0), axis z=0, x -> x + t z, t in an additive subgroup of index 2.
    Rows R in L\\{P}, columns m = lines through P other than L, entries +-1  -> must be a Hadamard matrix of order q.
 H: homology group of order (q-1)/2 (q odd), diag(a,1,1), a = g^2: centre P=(1,0,0), axis x=0.
    Rows R in L (q+1), columns m = lines through P (q+1), entry 0 iff m = PR -> must be a conference matrix C C^T = q I.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import idle
from gf import GF, pg2, apply

def orbits_of(perms, n):
    seen = [-1] * n; orbs = []
    for i in range(n):
        if seen[i] < 0:
            o = [i]; seen[i] = len(orbs); st = [i]
            while st:
                x = st.pop()
                for pm in perms:
                    y = pm[x]
                    if seen[y] < 0: seen[y] = len(orbs); o.append(y); st.append(y)
            orbs.append(o)
    return orbs, seen

def build(q, mats):
    F = GF(q)
    pts, idx, norm, lines = pg2(F)
    lid = {l: i for i, l in enumerate(lines)}
    pp = [[idx[norm(apply(F, M, P))] for P in pts] for M in mats]
    lp = [[lid[frozenset(pm[x] for x in l)] for l in lines] for pm in pp]
    return F, pts, idx, lines, pp, lp

def matrix(q, mats, P, Lpts_pred, homology):
    F, pts, idx, lines, pp, lp = build(q, mats)
    pOrb, pOf = orbits_of(pp, len(pts)); lOrb, lOf = orbits_of(lp, len(lines))
    c = idx[P]
    L = [i for i, l in enumerate(lines) if all(Lpts_pred(pts[x]) for x in l)][0]
    Lset = lines[L]
    ms = [i for i, l in enumerate(lines) if c in l and i != L]
    Rs = sorted(x for x in Lset if x != c)
    rows = []
    for R in Rs:
        cand = [i for i, l in enumerate(lines) if R in l and i != L and c not in l]
        o0 = lOf[min(cand)]
        line0 = [i for i in cand if lOf[i] == o0]
        assert len({len(line0)}) == 1
        ln = lines[line0[0]]
        row = []
        for m in ms:
            if R in lines[m]:
                row.append(0); continue
            nonfix = sorted(x for x in lines[m] if x != c and x not in Lset)
            orbs = sorted({pOf[x] for x in nonfix})
            assert len(orbs) == 2, ("orbits on m", len(orbs))
            hit = [x for x in nonfix if x in ln]
            assert len(hit) == 1
            row.append(1 if pOf[hit[0]] == min(orbs) else -1)
        rows.append(row)
    G = [[sum(a * b for a, b in zip(r1, r2)) for r2 in rows] for r1 in rows]
    return rows, G

def run_E(q):
    F = GF(q)
    # additive subgroup of index 2: elements whose coordinate 0 (base-p digit 0) is 0
    T = [t for t in range(q) if t % 2 == 0 and t != 0]
    gens = [[[1, 0, t], [0, 1, 0], [0, 0, 1]] for t in T]
    rows, G = matrix(q, gens, (1, 0, 0), lambda X: X[2] == 0, False)
    ok = all(G[i][j] == (q if i == j else 0) for i in range(len(G)) for j in range(len(G)))
    print(f"E q={q}: group order {len(T)+1} = q/2, matrix {len(rows)}x{len(rows[0])}, Hadamard (H H^T = qI): {ok}")

def run_H(q):
    F = GF(q)
    g = next(a for a in range(2, q) if len({pw for pw in [1]} | set(_pows(F, a))) == q - 1)
    a = F.mul[g][g]
    rows, G = matrix(q, [[[a, 0, 0], [0, 1, 0], [0, 0, 1]]], (1, 0, 0), lambda X: X[0] == 0, True)
    ok = all(G[i][j] == (q if i == j else 0) for i in range(len(G)) for j in range(len(G)))
    zeros = sum(r.count(0) for r in rows)
    print(f"H q={q}: group order {(q-1)//2}, matrix {len(rows)}x{len(rows[0])}, zeros {zeros}, conference (C C^T = qI): {ok}")

def _pows(F, a):
    x = a; out = []
    for _ in range(F.q - 1):
        out.append(x); x = F.mul[x][a]
    return out

if __name__ == "__main__":
    for q in (4, 8, 16): run_E(q)
    for q in (5, 7, 9, 11, 13, 25, 27): run_H(q)
