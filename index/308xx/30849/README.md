# 30849: wrong result: `nonlinsolve([2**m - 2 ** (2 * n), 4 * 2**m - 2 ** (4 * n)], m, n)`, where `m, n = symbols('m n', real=True)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30849](https://github.com/sympy/sympy/issues/30849) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-26 |
| **Updated** | 2026-10-27 |

## Body

sympy commit hash: bfb177ed523cfac92135da1c52997e1313d04fde

---

```python
In [1]: m, n = symbols('m n', real=True)

In [2]: str(nonlinsolve([2**m - 2 ** (2 * n), 4 * 2**m - 2 ** (4 * n)], m, n))
Out[2]: '{(log(2**(2*n))/log(2), Complexes)}'
```

---

Expected:

```python
'{(2, 1)}'
````
