# 18934: Integral cannot be evaluated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18934](https://github.com/sympy/sympy/issues/18934) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-03-23 |
| **Updated** | 2020-03-28 |

## Body

I cannot evaluate a simple integral

```python
import sympy as sp

x = sp.Symbol("x")
f = 1 / (sp.exp(x) + 1)
print(f.integrate((x, -5, 0)).evalf()) # fine
f = x / (sp.exp(x) + 1)
print(f.integrate((x, -5, 0)).evalf()) # will not do anything (returns without doing anything)
print(f.integrate((x, -5, 0), manual=True).evalf()) # works
```
Now this seems like a simple integral, so I don't know if it is expected or not.
