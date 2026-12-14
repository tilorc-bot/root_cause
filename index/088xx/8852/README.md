# 8852: match does not work properly for trigonometry function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8852](https://github.com/sympy/sympy/issues/8852) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2015-01-20 |
| **Updated** | 2019-03-22 |

## Body

Consider following code:
```
import sympy as sp

t = sp.Symbol('t')
eq = sp.sin(t) + 2*sp.sin(2*t) + sp.sin(3*t)

A, B, C, X = sp.Wild('A'), sp.Wild('B'), sp.Wild('C'), sp.Wild('X')
m = eq.match(A*sp.sin(X) + B*sp.sin(2*X) + C*sp.sin(3*X))
print m[A], m[B], m[C]
```
The answer is: `sin(t)/sin(2*t/3) sin(3*t)/sin(4*t/3) 2`, but expected answer is: 1 2 1

But for other examples answers are correct:
`eq = sp.sin(t) + sp.sin(2*t) + sp.sin(3*t)`
Answer is correct: 1 1 1

eq = `2*sp.sin(t) + 2*sp.sin(2*t) + 2*sp.sin(3*t)`
Answer is correct: 2 2 2

`eq = sp.sin(t) + 2*sp.sin(2*t) + 2*sp.sin(3*t)`
Answer is correct: 1 2 2

