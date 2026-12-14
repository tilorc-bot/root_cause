# 16481: Wrong results with .subs(x, oo)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16481](https://github.com/sympy/sympy/issues/16481) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-03-29 |
| **Updated** | 2022-02-08 |

## Body

In the following code, when substituting x for -infinity, both f and g should simplify to 1/k, but g gives the wrong result. The same issue is present in python3, sympy version 1.1.

```
import sympy as sy

print 'SymPy version:', sy.__version__  # 1.3

k = sy.Symbol('k', positive=True)
t = sy.Symbol('t', real=True)
x = sy.Symbol('x', real=True)

f = (sy.exp(k*x - k*t) + 1) / k
g = (sy.exp(k*(x - t)) + 1) / k

print f.subs(x, -sy.oo).simplify()  # 1/k -- correct.
print g.subs(x, -sy.oo).simplify()  # 1 -- incorrect.
```
