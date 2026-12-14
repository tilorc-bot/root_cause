# 27381: wrong solution to algebraic equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27381](https://github.com/sympy/sympy/issues/27381) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2024-12-18 |
| **Updated** | 2024-12-20 |

## Body

Code:
```python
import sympy
a, b = sympy.symbols('a b', real=True)
eqn = a*(2*sympy.sqrt(1-b**2)+1)-b*(2*sympy.sqrt(1-a**2)+1)
solutions = sympy.solve(eqn, b)
sympy.pprint(solutions)
``` 
result:
```python
⎡         -3⋅a       ⎤
⎢a, ─────────────────⎥
⎢        ________    ⎥
⎢       ╱      2     ⎥
⎣   4⋅╲╱  1 - a   + 5⎦
```
expected result:
```python
[a]
```
It can be easily verified by substitution that the second solution does not satisfy the equation.

sympy version: 1.13.3
