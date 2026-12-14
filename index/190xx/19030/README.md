# 19030: values passed to binomial().rewrite(gamma) || (factorial) don't agree with binomial()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19030](https://github.com/sympy/sympy/issues/19030) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2020-03-30 |
| **Updated** | 2020-04-01 |

## Body

values passed to binomial().rewrite(gamma) binomial().rewrite(factorial) don't agree with binomial() when substituted with values after rewriting
```python3
>>> n, k = symbols('n k', integer=True)
>>> for f in (gamma, factorial):
...        for i in range(-3,4):
...             for j in range(-3,4):
...                     if not Eq(binomial(n,k), binomial(n,k).rewrite(f)).subs({n:i,k:j}):
...                             f, i , j , binomial(n,k).subs({n:i,k:j}), binomial(n,k).rewrite(f).subs({n:i,k:j})
... 
(gamma, -3, 1, -3, nan)
(gamma, -3, 2, 6, nan)
(gamma, -3, 3, -10, nan)
(gamma, -2, 1, -2, nan)
(gamma, -2, 2, 3, nan)
(gamma, -2, 3, -4, nan)
(gamma, -1, 1, -1, nan)
(gamma, -1, 2, 1, nan)
(gamma, -1, 3, -1, nan)
(factorial, -3, 1, -3, nan)
(factorial, -3, 2, 6, nan)
(factorial, -3, 3, -10, nan)
(factorial, -2, 1, -2, nan)
(factorial, -2, 2, 3, nan)
(factorial, -2, 3, -4, nan)
(factorial, -1, 1, -1, nan)
(factorial, -1, 2, 1, nan)
(factorial, -1, 3, -1, nan)
```
that is
```python3
>>> binomial(n,k).subs({n:-1,k:3})
-1
>>> binomial(n,k).rewrite(gamma).subs({n:-1,k:3})
nan
```
is this is intended output or a side effect ?
I don't think this issue has been completely solved [#13890](https://github.com/sympy/sympy/issues/13980)
