# 30484: `integrals.meijerg` / wrong result: `integrate(-sqrt(1 / (x + 1)) / (x * sqrt(1 - x)), (x, S(1) / 5, S(1) / 2), meijerg=True)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30484](https://github.com/sympy/sympy/issues/30484) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-11 |
| **Updated** | 2026-10-29 |

## Body

sympy commit hash: 6aabf6ac9eddd1c5141ff9a3a35dcb53a7b02228 (current master, 2026/09/29)
python version: 3.12.3
OS: Ubuntu 24.04.4 LTS

---

```python
In [1]: %time integrate(-sqrt(1 / (x + 1)) / (x * sqrt(1 - x)), (x, S(1) / 5, S(1) / 2), meijerg=True).evalf(5)
CPU times: user 11.1 s, sys: 273 ms, total: 11.3 s
Wall time: 12.1 s
Out[1]: -0.97547 + 1.3719⋅ⅈ
```

---

Expected:

```python
-0.97547
```

