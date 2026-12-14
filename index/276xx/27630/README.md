# 27630: Symbolic solver can't find solution but numeric solver can

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27630](https://github.com/sympy/sympy/issues/27630) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-02-21 |
| **Updated** | 2025-02-21 |

## Body

```
# Equilateral square rotunda with edge length 2 (https://en.wikipedia.org/wiki/Rotunda_(geometry))
# p1 = (1+sqrt(2), 1, 0) (octagonal base)
# p2 = (a, a, b) (middle vertices)
# p3 = (sqrt(2), 0, b+c) (top square)
# dist(p1, p2) = 2**2 (edges connecting octagon and middle verts)
# dist(p2, p3) = 2**2 (edges connecting square and middle verts)
# a = b*(-1/(b+c))+1+sqrt(2) (the pentagons must be flat)
import sympy
from sympy.abc import a, b, c

e1 = sympy.parse_expr('(1+sqrt(2)-a)**2 + (1-a)**2 + b**2 - 4')
e2 = sympy.parse_expr('(a-sqrt(2))**2 + a**2 + c**2 - 4')
e3 = sympy.parse_expr('b*(-1/(b+c))+1+sqrt(2)-a')

# Gives these solutions: [{a: 1.75529493977520, b: 1.73070962403971, c: 0.895881224487400}]
print(sympy.nsolve((e1, e2, e3), (a, b, c), (1.5, 1.75, 0.9), dict=True))

for solution in sympy.solve((e1, e2, e3), (a, b, c), dict=True):
    print(solution)
    print(f'{{a: {solution[a].evalf()}, b: {solution[b].evalf()}, c: {solution[c].evalf()}}}')
```
