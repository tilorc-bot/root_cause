# 30438: `manualintegrate` / wrong result: `integrate(sqrt((a*x + b)/(c*x + d)), x, manual=True)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30438](https://github.com/sympy/sympy/issues/30438) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-08 |
| **Updated** | 2026-11-26 |

## Body

sympy commit hash: 3cbbd286f761fce70f38a94d982b6f485cfd4fd3 (current master)

---

```python
In [1]: x, a, b, c, d = symbols('x a b c d')

In [2]: f = sqrt((a*x + b)/(c*x + d))

In [3]: F = integrate(f, x, manual=True)

In [4]: N(f.subs({x: 4, a: 1, b: 0, c: 0, d: 1}), 6) - N(diff(F, x).subs({x: 4, a: 1, b: 0, c: 0, d: 1}), 6)
Out[4]: 2.00000
```

---

Expected = 0
