# 30443: wrong result: `manualintegrate(A * x / (a * x**2 + b * x + c), x)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30443](https://github.com/sympy/sympy/issues/30443) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-08 |
| **Updated** | 2026-10-25 |

## Body

sympy commit hash: 3cbbd286f761fce70f38a94d982b6f485cfd4fd3 (current master)

---

```python
In [1]: x, A, a, b, c = symbols('x A a b c')

In [2]: from sympy.integrals.manualintegrate import manualintegrate

In [3]: manualintegrate(A * x / (a * x**2 + b * x + c), x).subs({a: 0, b: 0, c: 3, A: 1})
Out[3]: 0
```

---

Expected:

```python
x**2 / 6
```
