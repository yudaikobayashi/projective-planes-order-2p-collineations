# Code

- `conds.py`: for every n <= 100 and prime p | n with n/p >= 2, compares the Bruck–Ryser condition (BR), Hughes' rational conditions for an elation of order p (HUG), the rational condition for the quotient design STD_p[n; n/p] (STDQ), and the Hadamard condition of the theorem (HAD, for n/p = 2; Theorem 1.1). Also positive controls in PG(2, q). Uses `fastq.py` (fast Hasse invariants of diagonal forms) and `hasse.py` (Hilbert symbols, Hughes' trivial component).
- `halfgroup_posctl.py`: in PG(2, q), builds the matrix of the proof for the elation group of order q/2 (q = 4, 8, 16) and checks H Hᵀ = qI; also the conference matrices for homology groups of order (q−1)/2. Uses `gf.py`.
- `hughes_check.py`: Section 3 of the paper (Hughes' equation x² = 2p y² + p z² for the type with p+1 fixed points: no small solution for p ≡ 5 (mod 8), solutions for p ≡ 1 (mod 8)) and the positive control for Theorem 1.4 (centraliser of a single Jordan block in PGL(3, q), q = 3, 5). Needs `sympy` and `numpy`.
- `table_2p.py`: the last table of Section 9 (orders n ≡ 2 (mod 4), n ≤ 400, allowed by Bruck–Ryser, and the bound on |Aut Π| from Theorems 1.6 and 1.7 when p = n/2 is prime and divides |Aut Π|). Needs `sympy`.
- `identity_check.py`: the counting identity of Lemma 5.2 in the form Σ c²|V_Ω| = |V| + n|V_L|, for abelian subgroups V of PGL(3, q), q = 3, 4, 5, 7 (592 pairs of a group and a line). Uses `pg.py`.
- `flag_controls.py`: positive controls in PG(2, 3) and PG(2, 9) for Lemma 5.3 and the case equations of Theorem 6.1 (a collineation of order 3 fixing exactly one flag and normalising an abelian group V with C_V(σ) = 1). Uses `pg.py`.
- `antiflag_control.py`: the two-line identity used in Step 4 of the proof of Theorem 7.2, for the group of order q + 1 fixing an antiflag of PG(2, q), q = 4, 16.
- `case_arithmetic.py`, `case_arithmetic_t.py`: the case equations of Theorems 6.1 and 7.2 for p < 3000 and p < 20000; they show which solutions survive the elementary divisibility conditions (exactly the families treated by the geometric arguments of the proofs). Need `sympy`.
- `zp2_complements.py`: for primes p < 3000 with ord_p(2) odd, the orders t > 1 of a complement allowed by Theorem 1.6(d) when S ≅ Z_p × Z_p (standard library only).
- `pg.py`: small PG(2, q) toolkit (q = 3, 4, 5, 7, 9).
- `idle.py`: lowers the process priority (Windows; does nothing elsewhere).
- `run.sh`: all runs; outputs go to `out/`. Expected outputs in `expected/`.

Requirements: Python 3; `conds.py`, `halfgroup_posctl.py`, `identity_check.py`, `flag_controls.py`, `antiflag_control.py` use only the standard library; `hughes_check.py` needs `sympy` and `numpy`; `table_2p.py`, `case_arithmetic.py`, `case_arithmetic_t.py` need `sympy`. The checks for Sections 5–8 are controls; the proofs do not depend on them.

Running times (one core, Idle priority, shared machine): `conds.py` about 5 minutes, `halfgroup_posctl.py` a few seconds, `hughes_check.py` about 30 seconds, `case_arithmetic.py` about 3 minutes, the others a few seconds.

Source licence: MIT (`LICENSE` in this directory).
