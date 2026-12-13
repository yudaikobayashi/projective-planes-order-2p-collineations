# Code

- `conds.py`: for every n <= 100 and prime p | n with n/p >= 2, compares the Bruck–Ryser condition (BR), Hughes' rational conditions for an elation of order p (HUG), the rational condition for the quotient design STD_p[n; n/p] (STDQ), and the Hadamard condition of the theorem (HAD, for n/p = 2; Theorem 1.1). Also positive controls in PG(2, q). Uses `fastq.py` (fast Hasse invariants of diagonal forms) and `hasse.py` (Hilbert symbols, Hughes' trivial component).
- `halfgroup_posctl.py`: in PG(2, q), builds the matrix of the proof for the elation group of order q/2 (q = 4, 8, 16) and checks H Hᵀ = qI; also the conference matrices for homology groups of order (q−1)/2. Uses `gf.py`.
- `hughes_check.py`: Section 3 of the paper (Hughes' equation x² = 2p y² + p z² for the type with p+1 fixed points: no small solution for p ≡ 5 (mod 8), solutions for p ≡ 1 (mod 8)) and the positive control for Theorem 1.4 (centraliser of a single Jordan block in PGL(3, q), q = 3, 5). Needs `sympy` and `numpy`.
- `idle.py`: lowers the process priority (Windows; does nothing elsewhere).
- `run.sh`: all runs; outputs go to `out/`. Expected outputs in `expected/`.

Requirements: Python 3; `conds.py` and `halfgroup_posctl.py` use only the standard library, `hughes_check.py` needs `sympy` and `numpy`.

Running times (one core, Idle priority, shared machine): `conds.py` about 5 minutes, `halfgroup_posctl.py` a few seconds, `hughes_check.py` about 30 seconds.

Source licence: MIT (`LICENSE` in this directory).
