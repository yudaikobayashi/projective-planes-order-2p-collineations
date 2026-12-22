#!/bin/bash
# Tables of Section 9, positive controls and checks; outputs go to out/, compare with expected/. Python 3 only.
set -e
cd "$(dirname "$0")"
mkdir -p out
python conds.py > out/conds.out                       # table n <= 100 and controls (a few minutes)
python halfgroup_posctl.py > out/halfgroup_posctl.log # Hadamard / conference matrices in PG(2,q)
python -I hughes_check.py > out/hughes_check.log      # Hughes equation for k = p+1; PG(2,q) centraliser control (needs sympy, numpy)
python table_2p.py > out/table_2p.out                 # last table of Section 9 (needs sympy)
python identity_check.py > out/identity_check.out     # Lemma 5.2 in PGL(3,q)
python flag_controls.py > out/flag_controls.out       # Lemma 5.3, Theorem 6.1 case equations: controls
python antiflag_control.py > out/antiflag_control.out # Theorem 7.2, Step 4: control
python case_arithmetic.py > out/case_arithmetic.out   # Theorem 6.1 case equations, p < 3000 (about 3 min; sympy)
python case_arithmetic_t.py > out/case_arithmetic_t.out # Theorem 7.2 case equations, p < 20000 (sympy)
python zp2_complements.py > out/zp2_complements.out   # Theorem 1.6(d): complements when S = Z_p^2
