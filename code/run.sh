#!/bin/bash
# Table of Section 3 and positive controls; outputs go to out/, compare with expected/. Python 3 only.
set -e
cd "$(dirname "$0")"
mkdir -p out
python conds.py > out/conds.out                       # table n <= 100 and controls (a few minutes)
python halfgroup_posctl.py > out/halfgroup_posctl.log # Hadamard / conference matrices in PG(2,q)
python -I hughes_check.py > out/hughes_check.log      # Hughes equation for k = p+1; PG(2,q) centraliser control (needs sympy, numpy)
