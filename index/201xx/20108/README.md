# 20108: Simplify x**2 / abs(x) to abs(x) if x is real

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20108](https://github.com/sympy/sympy/issues/20108) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-09-18 |
| **Updated** | 2025-12-07 |

## Body

I was surprised to find the following result:
```python
x = Symbol('x', real=True)
simplify(x**2 / abs(x))
```
```text
x**2/Abs(x)
```
Shouldn't it simplify to `Abs(x)` given that `x` is real? And inversely shouldn't simplifying `abs(x) / x**2` give `1 / abs(x)`? Or am I misinterpreting the purpose of simplify?

My current workaround is:
```python
def _abs_simplify(e: Expr) -> Expr:
    subs = {}
    for s in e.free_symbols:
        if s.is_real and not s.is_nonnegative:
            subs[s ** 2 / abs(s)] = abs(s)
            subs[abs(s) / s ** 2] = 1 / abs(s)
    return e.subs(subs)
```

