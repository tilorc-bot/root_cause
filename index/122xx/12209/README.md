# 12209: chop=True ignored on expressions with symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12209](https://github.com/sympy/sympy/issues/12209) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2017-02-22 |
| **Updated** | 2023-03-10 |

## Body

``evalf`` function got super useful option ``chop``. It works perfectly on numeric input

```python
>>> e = sympy.sympify('2e-17')
>>> e.evalf(n=5, chop=True)
0
```

but it is surprisingly to me why it fails when there are symbols in the expression:

```python
>>> e = sympy.sympify('2e-17 * x')
>>> e.evalf(n=5, chop=True)
2.0e-17*x
```
