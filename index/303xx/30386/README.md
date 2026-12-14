# 30386: wrong result: `function_range(cos(x) * cos(4 * x), x, S.Reals)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30386](https://github.com/sympy/sympy/issues/30386) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-02 |
| **Updated** | 2026-10-26 |

## Body

sympy commit hash: 48b80f446e32c88b60a79f0fce01b90e9cdd5703

---

```python
In [1]: from sympy.calculus.util import function_range

In [2]: function_range(cos(x) * cos(4 * x), x, S.Reals).inf.evalf(6)
Out[2]: -0.726955
expected result = -1.00000
```

---

Other comments:

```python
In [3]: (cos(x) * cos(4 * x)).subs(x, pi)
Out[3]: -1
```

---

https://github.com/sympy/sympy/issues/30386 and https://github.com/sympy/sympy/issues/30401 share the same root cause.


