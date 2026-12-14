# Lean 4 formalization

Lean 4 v4.37.0-rc1 with Mathlib v4.37.0-rc1. No `sorry`, no `native_decide`; `#print axioms` gives only `propext`, `Classical.choice`, `Quot.sound` for every result below.

| Paper | Lean | File |
|---|---|---|
| Hadamard matrices: none of order m ≡ 2 (mod 4), m > 2 (three-row argument) | `Order2p.no_hadamard` | `Order2p/Elation.lean` |
| Theorem 1.1 (no elation group of order n/2 with common centre and axis, n ≡ 2 mod 4, n > 2) | `Order2p.ProjectivePlane.no_half_elation_group` | `Order2p/Elation.lean` |
| Corollary 1.2 (no elation of order p for n = 2p) | `Order2p.ProjectivePlane.elation_eq_one_of_pow_prime` | `Order2p/Elation.lean` |
| Lemma 3.1 (fixed structure of an element of order p, n = 2p) | `card_fixedPts_cases`, `semi_elation_of_card_ne` | `Order2p/Flag.lean` |
| Theorem 1.3 (p ≡ 5 mod 8: every element of order p is a semi-elation) | `Order2p.semi_elation_of_hughes` | `Order2p/Hughes.lean` |
| Theorem 1.4 (C_G(σ) = ⟨σ⟩; Sylow p-subgroups of order p; \|N_G(⟨σ⟩)\| divides p(p−1)/4) | `Order2p.centralizer_eq_zpowers`, `card_sylow_eq`, `not_sq_dvd_card`, `card_normalizer_dvd` | `Order2p/Centralizer.lean` |
| Corollary 1.5 (n = 26) | `Order2p.corollary_26` | `Order2p/Centralizer.lean` |

Theorem 1.3 takes Hughes' theorem (the rational condition for a collineation of prime order with p + 1 fixed points) as the hypothesis `hHughes`; Hughes' theorem itself is not formalized. The number theory it is applied to (x² = 2p y² + p z² has only the trivial solution for p ≡ 5 mod 8) is proved, by descent.

Theorem 1.4 and Corollary 1.5 take two results of Hughes as hypotheses: (H1) `hOdd : Odd (Nat.card (Collineation pl))` (the collineation group has odd order) and (H2) `hH : HughesCondition pl p` (the condition of `hHughes`, for every collineation of order p). Neither is formalized.

Build: `lake build` (downloads Mathlib on first use).
