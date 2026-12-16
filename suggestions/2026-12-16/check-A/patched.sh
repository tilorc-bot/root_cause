set -e
cp -r --no-preserve=mode,ownership /opt/sympy-git /tmp/tree
cd /tmp/tree
git -c safe.directory='*' apply /s/p23223.diff
git -c safe.directory='*' status --short | head
cd /
PYTHONPATH=/tmp/tree timeout 500 python /s/try.py 5 6 7
