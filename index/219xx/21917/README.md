# 21917: Wrong result with `unify`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21917](https://github.com/sympy/sympy/issues/21917) |
| **State** | open |
| **Labels** | `Wrong Result`, `unify` |
| **Opened** | 2021-08-20 |
| **Updated** | 2021-08-21 |

## Body

SymPy's unify has some correctness problems for the following solutions

```python
from sympy.unify.core import Compound, Variable, unify

x = Variable('x')
y = Variable('y')
a = Compound('a', ())

gen = unify(Compound('f', (x, y)), Compound('f', (Compound('h', (a,)), x)))
mgu = next(gen)
# {x: h[a[]], y : x}

gen = unify(Compound('f', (x, y)), Compound('f', (y, x)))
mgu = next(gen)
# {x: y, y: x}

gen = unify(Compound('f', (x, y)), Compound('f', (Compound('f', (y,)), Compound('f', (x,)))))
mgu = next(gen)
# {x: f(y), y: f(x)}
```
