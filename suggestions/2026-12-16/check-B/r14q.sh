cp -r /opt/sympy-git /tmp/sp && chmod -R u+w /tmp/sp && cd /tmp/sp
sed -n 1740p sympy/integrals/meijerint.py
sed -i '1740s/res += powdenest(fac_\*r, polar=True)/from sympy.functions.elementary.complexes import unpolarify\n        res += unpolarify(fac_*r)/' sympy/integrals/meijerint.py
git diff --stat
cd / && PYTHONPATH=/tmp/sp timeout 500 python /s/r14.py
