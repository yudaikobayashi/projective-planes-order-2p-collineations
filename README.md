# Collineations of order p of projective planes of order 2p: no elation of order p (Hadamard matrix argument), semi-elations, and the projective plane of order 26

**Main theorem (Theorem 1.1).** If n ≡ 2 (mod 4) and n > 2, a projective plane of order n has no group of elations of order n/2 with a common centre and a common axis; in particular (Corollary 1.2) a projective plane of order 2p, p an odd prime, has no elation of order p.

In words: a projective plane whose order is twice an odd number has no group of elations of half that order with a common centre and axis, because such a group would produce a Hadamard matrix of the same order, and Hadamard matrices of such orders (greater than 2) do not exist; so planes of order 2p (for example the projective plane of order 26) have no elation of order p.

Why it matters: it is a statement of the same kind as Hughes' theorem (1957) that a plane of order n ≡ 2 (mod 4) has no collineation of order 2, and it holds for an infinite family of orders. For p ≡ 5 (mod 8) it determines how a collineation of order p can sit in the collineation group (Theorems 1.3, 1.4). For n = 26 it removes the elation of order 13, one of the types left open by Cigić (1986), and is one of the two ingredients of the proof of Cigić's conjecture on the plane of order 26 ([projective-plane-order-26-cigic-conjecture](https://github.com/yudaikobayashi/projective-plane-order-26-cigic-conjecture)).

> **Status.** **Not peer reviewed.** All proofs are by hand (in the paper) and were re-derived and checked separately; the table and the controls were computed.
> Theorem 1.1 is the case n ≡ 2 (mod 4) of a counting argument of Suetake (1999, 2001), who treated n ≡ 0 (mod 4); we claim no novelty for it beyond that case. We found no statement of Theorems 1.3 and 1.4 in the literature we could access.
> Most derivations and programs were made by AI (Claude, Anthropic) under the author's direction.

## Terms

- A **projective plane of order n** has n² + n + 1 points and as many lines; every line has n + 1 points, every point is on n + 1 lines, two points span one line and two lines meet in one point.
- A **collineation** is a permutation of the points that maps lines to lines.
- An **elation** with **centre** P and **axis** L (P on L) is a collineation that fixes every point of L and every line through P.
- A **semi-elation** (our name, not a standard term) is a collineation whose fixed structure is a single flag: it fixes exactly one point P and exactly one line L, and P is on L.

## Results

Numbers as in the paper ([`paper/main.pdf`](paper/main.pdf)).

- **Theorem 1.1.** Let n ≡ 2 (mod 4), n > 2. A projective plane of order n has no group of elations of order n/2 with a common centre and a common axis.
  *Proof idea:* the two orbits of such a group on the lines through each point of the axis give n pairwise orthogonal ±1 vectors of length n, i.e. a Hadamard matrix of order n, which needs 4 | n.
- **Corollary 1.2.** Let p be an odd prime. A projective plane of order 2p has no elation of order p (in particular, order 26 has no elation of order 13).
- **Theorem 1.3.** Let p ≡ 5 (mod 8) be prime. Every collineation of order p of a projective plane of order 2p is a semi-elation.
- **Theorem 1.4.** Let p ≡ 5 (mod 8) be prime, G the collineation group of a projective plane of order 2p, and σ ∈ G of order p. Then C_G(σ) = ⟨σ⟩, the Sylow p-subgroups of G have order p, and |N_G(⟨σ⟩)| divides p(p−1)/4.
- **Corollary 1.5.** For n = 26: every collineation σ of order 13 is a semi-elation, C_G(σ) = ⟨σ⟩, 13² does not divide |G|, and |N_G(⟨σ⟩)| divides 39.

Only p ≡ 1 (mod 4) matters (otherwise no plane of order 2p exists, by Bruck–Ryser). For p ≡ 1 (mod 8) (n = 34, 82, …) the type of collineation of order p with p + 1 fixed points is not excluded, and the method gives only that |C_G(σ)| divides p² for a semi-elation σ.

**Dependencies.** Two results of Hughes (1957) are used: (H1) for n ≡ 2 (mod 4), n > 2, the collineation group has odd order; (H2) Hughes' equation for a collineation of prime order (Theorem 2.5 of the Transactions paper), used to exclude the type with p + 1 fixed points for p ≡ 5 (mod 8). In Theorem 1.4, excluding elations of order 2 in the kernel of the centraliser on the axis relies on (H1); we know no other argument for that step. We could not read Hughes' originals; their statements were taken from secondary accounts, and the arithmetic of (H2) was redone. Also used: Bruck–Ryser (1949) and Bruck's bound m² ≤ n on proper subplanes (1955).

For n ≤ 100, the cases n = 10, 26, 34, 58, 74, 82 (elation of prime order n/2) pass the Bruck–Ryser condition and Hughes' rational conditions and are excluded only by Theorem 1.1.

## Contents

- Paper: [`paper/main.pdf`](paper/main.pdf) (source `paper/main.tex`).
- Code: [`code/`](code/): `conds.py` (table for n ≤ 100 and controls), `halfgroup_posctl.py` (Hadamard matrices in PG(2, q)), `hughes_check.py` (Hughes' equation; centraliser control in PG(2, q)); expected outputs in `code/expected/`.
- Lean 4: [`lean/`](lean/): Theorem 1.1, Corollary 1.2, Lemma 3.1, Theorem 1.3, Theorem 1.4 and Corollary 1.5 (the last three with Hughes' theorems as hypotheses); only the standard axioms, no `sorry`. See [`lean/README.md`](lean/README.md).

## Reproduction

```
cd code
mkdir -p out
python conds.py            > out/conds.out             # about 5 min (one core)
python halfgroup_posctl.py > out/halfgroup_posctl.log  # seconds
python -I hughes_check.py  > out/hughes_check.log      # about 30 s; needs sympy, numpy
```

or `bash code/run.sh`; compare with `code/expected/`. All three outputs were reproduced identically on 2026-12-14. Paper: `make -C paper` (latexmk, about 10 s).

## Related repositories

- [projective-planes-subplane-fixing-collineations](https://github.com/yudaikobayashi/projective-planes-subplane-fixing-collineations): an infinite family of orders with no collineation of prime order fixing a subplane of a given order (includes order 26, prime 23).
- [projective-plane-order-26-cigic-conjecture](https://github.com/yudaikobayashi/projective-plane-order-26-cigic-conjecture): Cigić's conjecture for the plane of order 26, and the possible orders of its collineation group.

## How to cite

```bibtex
@misc{Kobayashi2026order2p,
  author       = {Yudai Kobayashi},
  title        = {Collineations of order $p$ of projective planes of order $2p$},
  year         = {2026},
  howpublished = {\url{https://github.com/yudaikobayashi/projective-planes-order-2p-collineations}},
  note         = {Not peer reviewed}
}
```

Machine-readable: [`CITATION.cff`](CITATION.cff).

## Licence

Paper and text: CC BY 4.0 (attribution required). Code and Lean: MIT. See [`LICENSE`](LICENSE), [`code/LICENSE`](code/LICENSE) and [`lean/LICENSE`](lean/LICENSE).

## References

- D. R. Hughes, Generalized incidence matrices over group algebras, *Illinois J. Math.* 1 (1957), 545–551.
- D. R. Hughes, Collineations and generalized incidence matrices, *Trans. Amer. Math. Soc.* 86 (1957), 284–296.
- C. Suetake, Projective planes and Hadamard designs, *RIMS Kôkyûroku* 1109 (1999), 90–100; *J. Combin. Theory Ser. A* 93 (2001), 93–111.
- V. Cigić, A study of the full collineation group of the projective plane of order 26, *Publ. Inst. Math. (Beograd) (N.S.)* 40(54) (1986), 153–159.
- R. H. Bruck and H. J. Ryser, The nonexistence of certain finite projective planes, *Canad. J. Math.* 1 (1949), 88–93.
- R. H. Bruck, Difference sets in a finite group, *Trans. Amer. Math. Soc.* 78 (1955), 464–481.
