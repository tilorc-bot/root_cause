set -eu
cd /opt/sympy-git
git rev-parse HEAD
export PYTHONDONTWRITEBYTECODE=1
timeout 27 python -u /s/follow.py || echo "exit $?"
python -u /s/speed.py
git clone -q --shared . /tmp/tree
cd /tmp/tree
export PYTHONPATH=$PWD
git apply /s/cat/entries/15743/fixes/isolate-edge.diff
python -u /s/speed.py
