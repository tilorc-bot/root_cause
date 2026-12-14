# 30609: polys: `groebner([F1, F2 - b, F3 - c], x, y, z, order='lex')`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30609](https://github.com/sympy/sympy/issues/30609) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2026-09-28 |
| **Updated** | 2026-11-29 |

## Body

sympy commit hash: a1021ffb1f40f860960119e70e6329cd5937862c (current master)

---

```python
In [1]: from sympy import symbols, groebner

In [2]: x, y, z, b, c = symbols('x y z b c')

In [3]: F1 = (1 + x * y) ** 3 * z + y**2 * (1 + x * y) * (4 + 3 * x * y)

In [4]: F2 = y + 3 * x * (1 + x * y) ** 2 * z + 3 * x * y**2 * (4 + 3 * x * y)

In [5]: F3 = 2 * x - 3 * x**2 * y - x**3 * z

In [6]: groebner([F1, F2 - b, F3 - c], x, y, z, order='lex')
```
hangs for over 120 seconds.

