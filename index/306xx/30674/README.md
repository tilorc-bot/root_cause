# 30674: wrong result: `Sum((-1) ** n * x ** (2 * n + 1) / (2 * n + 1), (n, 1, oo)).doit().subs(x, 0)` returns `nan`; Expected = `0`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30674](https://github.com/sympy/sympy/issues/30674) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-05 |
| **Updated** | 2026-11-01 |

## Body

sympy commit hash: 319ea7a6186edf88bc23d502917242b10314ae51 (current master)

---

```python
In [1]: x = symbols('x')

In [2]: n = symbols('n', integer=True)

In [3]: Sum((-1) ** n * x ** (2 * n + 1) / (2 * n + 1), (n, 1, oo)).doit().subs(x, 0)
Out[3]: nan
```

---

Expected = 0, because:

```math
\text{when } x=0
```

```math
\forall n\in\{1,2,3,\ldots\},
\qquad
(-1)^n\frac{x^{2n+1}}{2n+1}=0
```

