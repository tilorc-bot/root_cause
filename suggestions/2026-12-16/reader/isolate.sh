set -eu
git clone -q --shared /opt/sympy-git /tmp/tree
cd /tmp/tree
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$PWD
git rev-parse HEAD
sed -n '1736,1741p' sympy/integrals/meijerint.py
sed -i '1740s/res += powdenest(fac_\*r, polar=True)/from sympy.functions.elementary.complexes import unpolarify\n        res += unpolarify(fac_*r)/' sympy/integrals/meijerint.py
git diff -- sympy/integrals/meijerint.py
python -u /s/narrow.py isolated
