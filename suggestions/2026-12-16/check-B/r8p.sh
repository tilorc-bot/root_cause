cp -r /opt/sympy-git /tmp/sp && chmod -R u+w /tmp/sp && cd /tmp/sp && git apply /s/$1 && echo applied && cd / && PYTHONPATH=/tmp/sp timeout 150 python /s/$2
