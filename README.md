# Collineations of projective planes of order 2p: no elation of order p (Hadamard matrix argument), normal Sylow p-subgroups, and the projective plane of order 26

**Main theorem (Theorem 1.6).** Let p ≥ 5 be prime and G a collineation group of a projective plane of order 2p. If p divides |G|, then a Sylow p-subgroup S of G is normal (it is the Fitting subgroup), S ≅ Z_p or Z_p × Z_p, G fixes a flag, and G = S ⋊ T with T cyclic of order t dividing (p−1)′, where m′ is the largest odd divisor of m; the non-trivial elements of T all fix the same Fano subplane. If S ≅ Z_p × Z_p and t > 1, then p = A² + B² with t | B and A ≡ ±1 (mod t), so t < √p.

**Theorem 1.7.** If moreover the multiplicative order of 2 modulo p is even (all p ≡ 5 (mod 8), and p = 17, 41, 97, 113, …), every collineation of order p is a semi-elation, |S| = p and |G| divides p·(p−1)′. For a Fermat prime p this gives G ≅ Z_p (order 34: if 17 divides |G| then G ≅ Z₁₇); for order 26: if 13 divides |G| then |G| ∈ {13, 39}.

**Theorem 1.1.** If n ≡ 2 (mod 4) and n > 2, a projective plane of order n has no group of elations of order n/2 with a common centre and a common axis; in particular (Corollary 1.2) a projective plane of order 2p, p an odd prime, has no elation of order p. This is not a new statement: it follows from a theorem of Mann (1944) on Latin squares by an argument that Hughes (1957, Illinois J. Math., §4) gave for n = 10. The proof here, by Hadamard matrices, is a different one.

In words: if a plane whose order is twice a prime p has a symmetry of order p at all, its whole symmetry group is small and rigid. It fixes one point and one line through it, and its order divides p times the odd part of p − 1. Theorem 1.1 is the basic ingredient: such a plane has no elation of order p, because a group of elations of half the order would produce a Hadamard matrix of order 2p, and Hadamard matrices of order ≡ 2 (mod 4) do not exist beyond order 2.

Why it matters: Theorems 1.6 and 1.7 hold for an infinite family of orders; the nearest general results we know (Ho 1985 for prime orders, Ho 1988 for orders pq with p, q odd primes) do not cover orders 2p. For n = 26, Theorem 1.1 (or Mann's theorem) removes the elation of order 13, one of the types left open by Cigić (1986), and is one of the two ingredients of the proof of Cigić's conjecture on the plane of order 26 ([projective-plane-order-26-cigic-conjecture](https://github.com/yudaikobayashi/projective-plane-order-26-cigic-conjecture)).

> **Status.** **Not peer reviewed.** All proofs are by hand (in the paper) and were re-derived and checked separately; the tables, the case equations and the controls were computed.
> *Known results.* Theorem 1.1 and Corollary 1.2 follow from Mann (1944, Corollary 2, p. 250: a Latin square of side 4k + 2 with a subsquare of side 2k + 1 has no orthogonal mate) by the argument of Hughes (1957, Illinois J. Math., §4, pp. 549–550): the elation group gives a subgroup of order n/2 in the additive loop of a planar ternary ring, whose Cayley table is one of n − 1 mutually orthogonal Latin squares. Hughes writes this only for n = 10; the same argument works for every n ≡ 2 (mod 4), n > 2, but we did not find the general statement written down. The proof here is another proof, the case n ≡ 2 (mod 4) of a counting argument of Suetake (1999, 2001), who treated n ≡ 0 (mod 4). Proposition 2.2 is Hughes (1957, Illinois J. Math., Theorem 3.2). Lemma 3.2 is a special case of a theorem of Lander (1981; also in his book, 1983, Theorem 3.20(2)), and the counting identity of Lemma 5.2 is a special case of Ho (1985), Proposition 2.1. Dembowski (1968, 4.1.12 and 4.1.13) gives the case of involutory elations; we did not find the statement for elation groups of order n/2 in the pages of his book that we could read.
> *Literature search.* We did not find Theorems 1.3, 1.4, 1.6, 1.7, 6.1, 7.2, Proposition 1.9 or Lemma 8.4 in the literature we searched. Cigić (1986) proves for order 26 that the full collineation group is a {3, 5, 13, 23}-group. Of Nowlin Brown (1976) we could read only the zbMATH review, and of Dembowski's book (1968) only parts. Not consulted, because we could not obtain it: the book of Hughes and Piper.
> Most derivations and programs were made by AI (Claude, Anthropic) under the author's direction.

## Terms

- A **projective plane of order n** has n² + n + 1 points and as many lines; every line has n + 1 points, every point is on n + 1 lines, two points span one line and two lines meet in one point.
- A **collineation** is a permutation of the points that maps lines to lines.
- An **elation** with **centre** P and **axis** L (P on L) is a collineation that fixes every point of L and every line through P.
- A **semi-elation** (our name, not a standard term) is a collineation whose fixed structure is a single flag: it fixes exactly one point P and exactly one line L, and P is on L.
- A collineation of order p of a plane of order 2p fixes 1, p + 1 or 2p + 1 points, all on one line (Lemma 3.1); with 1 it is a semi-elation, with 2p + 1 an elation; with p + 1 we say it is **of type p + 1**.
- The **Fitting subgroup** F(G) is the largest nilpotent normal subgroup of G.

## Results

Numbers as in the paper ([`paper/main.pdf`](paper/main.pdf)).

- **Theorem 1.1.** Let n ≡ 2 (mod 4), n > 2. A projective plane of order n has no group of elations of order n/2 with a common centre and a common axis.
  *Proof idea:* the two orbits of such a group on the lines through each point of the axis give n pairwise orthogonal ±1 vectors of length n, i.e. a Hadamard matrix of order n, which needs 4 | n.
- **Corollary 1.2.** Let p be an odd prime. A projective plane of order 2p has no elation of order p (in particular, order 26 has no elation of order 13). Theorem 1.1 and Corollary 1.2 also follow from Mann (1944); see Status.
- **Theorem 1.3.** Let p ≡ 5 (mod 8) be prime. Every collineation of order p of a projective plane of order 2p is a semi-elation.
- **Theorem 1.4.** Let p ≡ 5 (mod 8) be prime, G the collineation group of a projective plane of order 2p, and σ ∈ G of order p. Then C_G(σ) = ⟨σ⟩, the Sylow p-subgroups of G have order p, and |N_G(⟨σ⟩)| divides p(p−1)/4.
- **Corollary 1.5.** For n = 26: every collineation σ of order 13 is a semi-elation, C_G(σ) = ⟨σ⟩, 13² does not divide |G|, and |N_G(⟨σ⟩)| divides 39.
- **Theorem 1.6** (main theorem). Let p ≥ 5 be prime, G a collineation group of a plane of order 2p with p | |G|, S a Sylow p-subgroup. Then S is normal, S = F(G), S ≅ Z_p or Z_p × Z_p, and G fixes a flag. If |S| = p, then C_G(S) = S and G/S is cyclic of order dividing (p−1)′. If |S| = p², then S contains semi-elations and collineations of type p + 1, |G| = p²t with t | (p−1)′, and if t > 1 then p = A² + B², t | B, A ≡ ±1 (mod t) (so for p = 89, 233, 1433, 1913, 2969, S ≅ Z_p² forces G = S; for p = 73, t ∈ {1, 3}). Lemma 8.4 describes S ≅ Z_p²: four regular point orbits off the fixed line, with a 4×4 orbit intersection matrix determined by the odd α, β with α² + β² = 2p.
  *Proof idea:* G has odd order (Hughes; proof included as Proposition 2.2), hence is solvable. Its Fitting subgroup can contain no prime r ≠ p, because then an elementary abelian normal r-subgroup V would be acted on fixed-point-freely by an element of order p, and Theorems 6.1 and 7.2 show that this is impossible. They count the orbits of V on the fixed line with a standard identity, Σ c²|V_Ω| = |V| + n, and use Bruck's subplane bound and the theorem of Jungnickel–Vedder on abelian planar difference sets.
- **Theorem 1.7.** If p ≥ 5 and the order of 2 modulo p is even, every collineation of order p is a semi-elation, and if p | |G| then G = ⟨σ⟩ ⋊ T with σ a semi-elation and T cyclic of order dividing (p−1)′, acting faithfully. (Contains Theorem 1.3 and strengthens Theorem 1.4: N_G(⟨σ⟩) = G.)
- **Corollary 1.8.** Fermat primes p ≥ 5: if p | |G| then G ≅ Z_p. Order 26: if 13 | |G| then |G| ∈ {13, 39}.
- **Proposition 1.9.** In all cases of Theorem 1.6, G = S ⋊ T with T cyclic; if T ≠ 1, all non-trivial elements of T fix the same subplane of order 2 (a Fano plane) through the fixed flag, and T is semi-regular off it.
- **Proposition 2.2** (Hughes 1957, Illinois J. Math., Theorem 3.2 and Corollary, pp. 548–549; self-contained proof). If n ≡ 2 (mod 4), n > 2, a plane of order n has no collineation of order 2.
- **Lemma 3.2** (Lander 1981, special case; also Lander 1983, Theorem 3.20(2); proof included). If n is divisible by an odd power of 2 and q is an odd prime with the order of 2 modulo q even, a collineation of order q fixes an odd number of points.
- **Theorems 6.1 and 7.2.** Let p ≥ 5, σ a collineation of order p of a plane of order 2p (a semi-elation or of type p + 1), r ≠ 2, p a prime, and V an elementary abelian r-group normalised by σ with C_V(σ) = 1. Then V = 1.

**Relation to the first version (2026-12-14).** Theorems 1.3 and 1.4 treated only p ≡ 5 (mod 8) and only C_G(σ) and N_G(⟨σ⟩). They are superseded by Theorems 1.6 and 1.7 but kept, with their proofs, as they are and as formalised in Lean. In the PDF of the first version the definition took the number 1.3, so Theorems 1.3, 1.4 and Corollary 1.5 appeared there as 1.4, 1.5, 1.6; the numbers above (and in the Lean files) are the intended ones and are now also the numbers in the PDF.

**Table** (Section 9; when p = n/2 divides the order of Aut Π):

| n | p | order of 2 mod p | order of Aut Π divides |
|---|---|---|---|
| 26 | 13 | 12 | 13·3 |
| 34 | 17 | 8 | 17 (G ≅ Z₁₇) |
| 58 | 29 | 28 | 29·7 |
| 74 | 37 | 36 | 37·9 |
| 82 | 41 | 20 | 41·5 |
| 106 | 53 | 52 | 53·13 |
| 122 | 61 | 60 | 61·15 |
| 146 | 73 | 9 | 73·9, or 73² or 73²·3 (if S ≅ Z₇₃²) |
| 178 | 89 | 11 | 89·11, or G ≅ Z₈₉² |
| 194 | 97 | 48 | 97·3 |

(n = 10: no plane exists.) For 202 ≤ n = 2p ≤ 394 (n = 202, 218, 226, 274, 298, 314, 346, 362, 386, 394) the order of 2 is always even and |Aut Π| divides p·(p−1)′.

**Open.** S ≅ Z_p × Z_p and S generated by a collineation of type p + 1 are not excluded when the order of 2 modulo p is odd (p = 73, 89, …); the complement T is not excluded in general (for n = 26, |T| ∈ {1, 3}; for S ≅ Z_p², t = 3 and 5 always pass the condition above); nothing is said when p does not divide |G|, or for orders n ≡ 2 (mod 4) that are not twice a prime (18, 50, 90, 98, …) beyond Lemma 3.2.

**Dependencies.** (H1) Hughes (1957, Illinois J. Math., Theorem 3.2): for n ≡ 2 (mod 4), n > 2, a plane of order n has no collineation of order 2, so every collineation group has odd order. The paper also proves (H1) itself (Proposition 2.2: an involution is a Baer involution or an elation; an involutory elation would give n pairwise orthogonal ±1 vectors of length n²/2 ≡ 2 (mod 4), the same counting as for Theorem 1.1). (H2) Hughes' equation for a collineation of prime order (Theorems 3.1 and 3.2 of the Transactions paper, in the simplified form (i) given after them; earlier versions of this page cited it wrongly as Theorem 2.5) is used only in the first proof of Theorem 1.3; Corollary 3.3 gives a second proof without it. Theorems 1.4, 1.6, 1.7 and Proposition 1.9 use (H1), and Theorems 1.6 and 1.7 also use the Feit–Thompson theorem. Also used: Bruck–Ryser (1949), Bruck's bound on proper subplanes (1955), and Jungnickel–Vedder (1984) or Wilbrink (1985) on abelian planar difference sets.

For n ≤ 100, the cases n = 10, 26, 34, 58, 74, 82 (elation of prime order n/2) pass the Bruck–Ryser condition and Hughes' rational conditions and are excluded by Theorem 1.1 (or by Mann's theorem).

## Contents

- Paper: [`paper/main.pdf`](paper/main.pdf) (source `paper/main.tex`).
- Code: [`code/`](code/): `conds.py` (table for n ≤ 100 and controls), `halfgroup_posctl.py` (Hadamard matrices in PG(2, q)), `hughes_check.py` (Hughes' equation; centraliser control in PG(2, q)), `table_2p.py` (table of the collineation group bounds), and checks for Sections 5–8 (`identity_check.py`, `flag_controls.py`, `antiflag_control.py`, `case_arithmetic.py`, `case_arithmetic_t.py`); see [`code/README.md`](code/README.md). Expected outputs in `code/expected/`.
- Lean 4: [`lean/`](lean/): Theorem 1.1, Corollary 1.2, Lemma 3.1, Theorem 1.3, Theorem 1.4 and Corollary 1.5 (the last three with Hughes' theorems as hypotheses); only the standard axioms, no `sorry`. The results added in the second version (Lemma 3.2 and Sections 5–8) are not formalised. See [`lean/README.md`](lean/README.md).

## Reproduction

```
cd code
mkdir -p out
python conds.py            > out/conds.out             # about 5 min (one core)
python halfgroup_posctl.py > out/halfgroup_posctl.log  # seconds
python -I hughes_check.py  > out/hughes_check.log      # about 30 s; needs sympy, numpy
python table_2p.py         > out/table_2p.out          # needs sympy
python identity_check.py   > out/identity_check.out
python flag_controls.py    > out/flag_controls.out
python antiflag_control.py > out/antiflag_control.out
python case_arithmetic.py  > out/case_arithmetic.out   # about 3 min; needs sympy
python case_arithmetic_t.py > out/case_arithmetic_t.out # needs sympy
```

or `bash code/run.sh`; compare with `code/expected/`. The first three outputs were reproduced identically on 2026-12-14, the others were produced on 2026-12-22. Paper: `make -C paper` (latexmk, about 10 s).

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

- R. H. Bruck, Difference sets in a finite group, *Trans. Amer. Math. Soc.* 78 (1955), 464–481.
- R. H. Bruck and H. J. Ryser, The nonexistence of certain finite projective planes, *Canad. J. Math.* 1 (1949), 88–93.
- V. Cigić, A study of the full collineation group of the projective plane of order 26, *Publ. Inst. Math. (Beograd) (N.S.)* 40(54) (1986), 153–159.
- P. Dembowski, *Finite Geometries*, Springer, 1968 (read in part).
- W. Feit and J. G. Thompson, Solvability of groups of odd order, *Pacific J. Math.* 13 (1963), 775–1029.
- C. Y. Ho, Finite projective planes that admit a strongly irreducible collineation group, *Canad. J. Math.* 37 (1985), 579–611.
- C. Y. Ho, Projective planes of order 15 and other odd composite orders, *Geom. Dedicata* 27 (1988), 49–64.
- D. R. Hughes, Generalized incidence matrices over group algebras, *Illinois J. Math.* 1 (1957), 545–551.
- D. R. Hughes, Collineations and generalized incidence matrices, *Trans. Amer. Math. Soc.* 86 (1957), 284–296.
- D. Jungnickel and K. Vedder, On the geometry of planar difference sets, *European J. Combin.* 5 (1984), 143–148.
- E. S. Lander, Symmetric designs and self-dual codes, *J. London Math. Soc. (2)* 24 (1981), 193–204 (abstract only).
- E. S. Lander, *Symmetric Designs: An Algebraic Approach*, Cambridge University Press, 1983 (read in part).
- H. B. Mann, On orthogonal Latin squares, *Bull. Amer. Math. Soc.* 50 (1944), 249–257.
- J. M. Nowlin Brown, Odd order elations in projective planes of certain even orders, *Proc. 7th Southeastern Conf.* (1976), 191–202 (not obtained; review only).
- E. T. Parker and L. Somer, A partial generalization of Mann's theorem concerning orthogonal Latin squares, *Canad. Math. Bull.* 31 (1988), 409–413 (restates Mann's theorem as Theorem 1).
- C. Suetake, Projective planes and Hadamard designs, *RIMS Kôkyûroku* 1109 (1999), 90–100; *J. Combin. Theory Ser. A* 93 (2001), 93–111.
- C. Suetake, Projective planes and divisible designs, *Int. J. Math. Game Theory Algebra* 11 (2001), 15–33 (review only).
- H. A. Wilbrink, A note on planar difference sets, *J. Combin. Theory Ser. A* 38 (1985), 94–95.
