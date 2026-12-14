# 27624: sympy takes so long to solve a solvable system of polynomial equations symbolically

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27624](https://github.com/sympy/sympy/issues/27624) |
| **State** | open |
| **Labels** | `Performance`, `solvers`, `solvers.solve` |
| **Opened** | 2025-02-20 |
| **Updated** | 2025-03-03 |

## Body

Run this script:
```
# Calculate symbolic coordinates for https://polytope.miraheze.org/wiki/Deltified_augmented_rhombic_dodecahedron
# (a,0,0)
# (b,b,0)
# (c,c,c)
# (a-b)**2+b**2=1
# (a-c)**2+2*(c**2)=1
# 2*((b-c)**2)+c**2=1
import sympy
from sympy.abc import a, b, c

e1 = sympy.parse_expr('(a-b)**2 + b**2 - 1')
e2 = sympy.parse_expr('(a-c)**2 + 2*(c**2) - 1')
e3 = sympy.parse_expr('2*((b-c)**2) + c**2 - 1')

# Gives a numeric solution of [{a: 1.20473877876750, b: 0.972708583546949, c: 0.297651760126224}]
print(sympy.nsolve((e1, e2, e3), (a, b, c), (1.2, 1, 0.5), dict=True))

for solution in sympy.solve((e1, e2, e3), (a, b, c), dict=True):
    print(solution)
    print(f'{{a: {solution[a].evalf()}, b: {solution[b].evalf()}, c: {solution[c].evalf()}}}')
```
