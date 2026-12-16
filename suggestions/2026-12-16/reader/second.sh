set -eu
cd /opt/sympy-git
git rev-parse HEAD
grep -in -A12 "iteration over sets" doc/src/modules/sets.rst || true
grep -in -E "tight|enclos" sympy/calculus/accumulationbounds.py || true
grep -in -B3 -A3 "unevaluated" doc/src/tutorials/intro-tutorial/calculus.rst | head -35
grep -in -B2 -A4 "order of.*hint" sympy/core/function.py || true
export PYTHONPATH=$PWD PYTHONDONTWRITEBYTECODE=1
check(){
 echo "$@"
 timeout 28 python -u /s/cases.py "$1" || echo "exit $?"
}
for mode in more phase frac root2 heavy; do check "$mode";done
git clone -q --shared . /tmp/tree
cd /tmp/tree
export PYTHONPATH=$PWD
patchcase(){
 mode=$1
 shift
 echo testing "$@"
 for p do git apply --include='sympy/*' "/s/cat/entries/${p%/*}/fixes/${p#*/}.diff";done
 check "$mode"
 for p do git apply -R --include='sympy/*' "/s/cat/entries/${p%/*}/fixes/${p#*/}.diff";done
}
patchcase trig 23223/periodic-inequalities
patchcase frac 23223/periodic-inequalities
patchcase matrix 26288/derivatives 31748/congruence 31708/accumbounds
patchcase nonlin 17594/preserve-conditions
patchcase beta 31365/shifted-powers
patchcase heavy 29792/meijerint-shifts
patchcase root 30236/binomial-root
patchcase root2 30236/binomial-root
patchcase logs 31254/combined
