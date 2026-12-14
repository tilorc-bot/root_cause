# 30236: wrong result: `integrate(x**2 / sqrt(a**2 - x**2), x)`, `integrate(1/(x*sqrt(x**2 - a**2)), x)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30236](https://github.com/sympy/sympy/issues/30236) |
| **State** | open |
| **Labels** | `integrals.meijerg` |
| **Opened** | 2026-08-10 |
| **Updated** | 2026-10-25 |

## Body

sympy commit hash: c0a595d78fb2a2c4b0dfa7f2ee720fde84918c6c

---

```python
In [1]: x, a = symbols('x a')

In [2]: f = x**2 / sqrt(a**2 - x**2)

In [3]: F = integrate(f, x)

In [4]: N(f.subs({x: -3, a: 2}), 6) - N(diff(F, x).subs({x: -3, a: 2}), 6)
Out[4]: -1.78885⋅ⅈ
```

Expected = 0
