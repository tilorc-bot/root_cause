set -eu
cd /opt/sympy-git
git rev-parse HEAD
export PYTHONDONTWRITEBYTECODE=1
sed -n '480,486p' sympy/solvers/inequalities.py
python -u /s/narrow.py base
python -u /s/narrow.py probe
git clone -q --shared . /tmp/tree
cd /tmp/tree
export PYTHONPATH=$PWD
git apply /s/cat/entries/30236/fixes/binomial-root.diff
python -u /s/narrow.py binomial
git apply -R /s/cat/entries/30236/fixes/binomial-root.diff
git apply /s/cat/entries/28799/fixes/matrix-gradient.diff
python -u /s/narrow.py gradient
