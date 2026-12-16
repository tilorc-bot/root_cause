set -eu
cd /opt/sympy-git
git rev-parse HEAD
export PYTHONPATH=$PWD PYTHONDONTWRITEBYTECODE=1
check(){
 echo "$@"
 timeout 28 python -u /s/cases.py "$1" || echo "exit $?"
}
for mode in trig matrix nonlin originalbeta root poly logs; do check "$mode";done
