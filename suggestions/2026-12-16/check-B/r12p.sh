cp -r /opt/sympy-git /tmp/sp && chmod -R u+w /tmp/sp && cd /tmp/sp && git apply /s/p31365.diff && echo applied && cd / && for p in a b c; do PYTHONPATH=/tmp/sp timeout 200 python /s/r12.py $p; done
