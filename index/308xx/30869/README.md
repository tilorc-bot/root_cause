# 30869: `integrate(log((1 + cos(x) / 2) / (1 - cos(x) / 2)) / cos(x), (x, 0, pi))` hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30869](https://github.com/sympy/sympy/issues/30869) |
| **State** | open |
| **Labels** | `Performance`, `integrals`, `integrals.heurisch` |
| **Opened** | 2026-10-28 |
| **Updated** | 2026-11-07 |

## Body

sympy commit hash: 5b861e4c4a06d56bac4b3f1398985416ae6ec6c7 (current master)

---

```python
integrate(log((1 + cos(x) / 2) / (1 - cos(x) / 2)) / cos(x), (x, 0, pi))
```

hangs for over 60 seconds.

---

Expected:

```python
pi**2 / 3
```
