# 30404: `integrals.meijerg` / wrong result: `integrate(sqrt(1 - x) * log(1 - x), (x, 0, 1))`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30404](https://github.com/sympy/sympy/issues/30404) |
| **State** | open |
| **Labels** | `integrals.meijerg` |
| **Opened** | 2026-09-03 |
| **Updated** | 2026-10-25 |

## Body

sympy commit hash: 48b80f446e32c88b60a79f0fce01b90e9cdd5703

---

```python
In [1]: integrate(sqrt(1 - x) * log(1 - x), (x, 0, 1))
Out[1]: 0
```

Expected = `-4/9`

---

Other comments:

```python
In [2]: Integral(sqrt(1 - x) * log(1 - x), (x, 0, 1)).evalf(5)
Out[2]: -0.44444

In [3]: integrate(sqrt(1 - x) * log(1 - x), (x, 0, 1), meijerg=True)
Out[3]: 0
expected result = -4/9

In [4]: integrate(sqrt(1 - x) * log(1 - x), (x, 0, 1), meijerg=False)
Out[4]: -4/9

In [5]: integrate(sqrt(1 - x) * log(1 - x), (x, 0, 1), manual=True)
Out[5]: -4/9


