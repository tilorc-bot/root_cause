# 30448: wrong result / `Expr._eval_interval`: `integrate((exp(I * x) + exp(-I * x) + 1) / (a + b * x), (x, 0, 2 * pi), manual=True)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30448](https://github.com/sympy/sympy/issues/30448) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-09 |
| **Updated** | 2026-11-01 |

## Body

sympy commit hash: 3cbbd286f761fce70f38a94d982b6f485cfd4fd3 (current master)

---

```python
In [1]: a, b, x = symbols('a b x')

In [2]: integrate((exp(I * x) + exp(-I * x) + 1) / (a + b * x), (x, 0, 2 * pi), manual=True).subs({a: 1, b: 0})
Out[2]: 0
```

---

Expected: 

```python
2 * pi
```

