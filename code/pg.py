# Small PG(2,q) toolkit (q = 3,4,5,7,9). Elements of GF(q) are ints 0..q-1.
import itertools, random
class GF:
    def __init__(s, q):
        s.q = q
        prim = {3:(3,None),5:(5,None),7:(7,None),4:(2,(1,1,1)),9:(3,(1,0,1)),2:(2,None)}  # x^2+x+1 ; x^2+1
        p, f = prim[q]; s.p = p
        if f is None:
            s.add = [[(a+b)%p for b in range(q)] for a in range(q)]
            s.mul = [[(a*b)%p for b in range(q)] for a in range(q)]
        else:
            def dec(a): return (a%p, a//p)
            def enc(c): return c[0]+p*c[1]
            s.add = [[enc(((dec(a)[0]+dec(b)[0])%p,(dec(a)[1]+dec(b)[1])%p)) for b in range(q)] for a in range(q)]
            def m(a,b):
                a0,a1 = dec(a); b0,b1 = dec(b)
                c0 = a0*b0; c1 = a0*b1+a1*b0; c2 = a1*b1
                # x^2 = -f1 x - f0
                c0 -= c2*f[0]; c1 -= c2*f[1]
                return enc((c0%p, c1%p))
            s.mul = [[m(a,b) for b in range(q)] for a in range(q)]
        s.neg = [next(b for b in range(q) if s.add[a][b]==0) for a in range(q)]
        s.inv = [0]+[next(b for b in range(q) if s.mul[a][b]==1) for a in range(1,q)]
    def matvec(s, M, x):
        r = []
        for i in range(3):
            t = 0
            for j in range(3): t = s.add[t][s.mul[M[i][j]][x[j]]]
            r.append(t)
        return tuple(r)
    def matmul(s, A, B):
        return tuple(tuple(s.matvec(A, [B[0][j],B[1][j],B[2][j]])[i] for j in range(3)) for i in range(3))
    def norm(s, x):
        for i in range(3):
            if x[i]:
                c = s.inv[x[i]]; return tuple(s.mul[c][t] for t in x)
        return None
    def det(s, M):
        a = s.add; m = s.mul; n = s.neg
        def d2(p,q_,r,t): return a[m[p][t]][n[m[q_][r]]]
        return a[a[m[M[0][0]][d2(M[1][1],M[1][2],M[2][1],M[2][2])]][n[m[M[0][1]][d2(M[1][0],M[1][2],M[2][0],M[2][2])]]]][m[M[0][2]][d2(M[1][0],M[1][1],M[2][0],M[2][1])]]

class Plane:
    def __init__(s, q):
        s.F = F = GF(q); s.q = q
        s.pts = sorted({F.norm(x) for x in itertools.product(range(q), repeat=3) if any(x)})
        s.idx = {x:i for i,x in enumerate(s.pts)}
        s.v = len(s.pts)
        # lines: coordinate vectors l, point x on l iff l.x=0
        def dot(l,x):
            t = 0
            for j in range(3): t = F.add[t][F.mul[l[j]][x[j]]]
            return t
        s.lines = [frozenset(i for i,x in enumerate(s.pts) if dot(l,x)==0) for l in s.pts]
        s.lidx = {L:i for i,L in enumerate(s.lines)}
    def perm(s, M):
        return tuple(s.idx[s.F.norm(s.F.matvec(M, x))] for x in s.pts)
    def lperm(s, g):
        return tuple(s.lidx[frozenset(g[i] for i in L)] for L in s.lines)

def compose(g,h): return tuple(g[i] for i in h)   # g after h
def pinv(g):
    r = [0]*len(g)
    for i,x in enumerate(g): r[x]=i
    return tuple(r)
def porder(g):
    e = tuple(range(len(g))); h = g; k = 1
    while h != e: h = compose(g,h); k += 1
    return k
def ppow(g,k):
    r = tuple(range(len(g)))
    for _ in range(k): r = compose(g,r)
    return r
def generate(gens, limit=200000):
    e = tuple(range(len(gens[0]))); S = {e}; fr = [e]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                y = compose(g,x)
                if y not in S:
                    S.add(y); nf.append(y)
                    if len(S) > limit: raise RuntimeError('too big')
        fr = nf
    return S
def orbits(G, n):
    seen = [False]*n; res = []
    for i in range(n):
        if not seen[i]:
            o = {g[i] for g in G}
            for x in o: seen[x] = True
            res.append(frozenset(o))
    return res
def rand_gl(pl):
    F = pl.F
    while True:
        M = tuple(tuple(random.randrange(pl.q) for _ in range(3)) for _ in range(3))
        if F.det(M): return M
