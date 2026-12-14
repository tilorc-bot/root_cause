# 30559: polys: `modgcd_bivariate(-(x**3) * y + x**3 - 2 * x**2 * y**3 + 2 * x**2 * y**2, x**3 * y**3 - x**3 * y**2)` hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30559](https://github.com/sympy/sympy/issues/30559) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-22 |
| **Updated** | 2026-11-01 |

## Body

sympy commit hash: fe6ffa53d1464e4ac139088b178e61cb645eb30a (current master)

---

```python
In [1]: from sympy.polys.modulargcd import modgcd_bivariate

In [2]: from sympy.polys import ring, ZZ

In [3]: R, x, y = ring('x, y', ZZ)

In [4]: modgcd_bivariate(-(x**3) * y + x**3 - 2 * x**2 * y**3 + 2 * x**2 * y**2, x**3 * y**3 - x**3 * y**2)
```

hangs.

---

Expected:

```python
(x**2*y - x**2, -x - 2*y**2, x*y**2)
```

