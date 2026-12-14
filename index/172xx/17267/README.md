# 17267: S.Reals give error on using symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17267](https://github.com/sympy/sympy/issues/17267) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2019-07-26 |
| **Updated** | 2019-08-02 |

## Body

Code:
```python3
>>> from sympy import symbols, S
>>> k = symbols('k')
>>> a = S.Reals**k
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/ritesh/Desktop/sympy/sympy/sets/sets.py", line 590, in __pow__
    if not sympify(exp).is_Integer and exp >= 0:
  File "/home/ritesh/Desktop/sympy/sympy/core/relational.py", line 309, in __nonzero__
    raise TypeError("cannot determine truth value of Relational")
TypeError: cannot determine truth value of Relational
```
`S.Reals**k` is used to define the `set` of multivariate distributions, where `k` is `no. of rows` of matrix parameter. I think that symbolic `k` should be allowed.
