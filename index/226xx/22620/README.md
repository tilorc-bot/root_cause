# 22620: BUG: Unevaluated Expectation loses domain?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22620](https://github.com/sympy/sympy/issues/22620) |
| **State** | open |
| **Labels** | `assumptions`, `stats` |
| **Opened** | 2021-12-07 |
| **Updated** | 2026-11-15 |

## Body

If I have the code:

```python
A = Normal("a", mu, sigma)
A-E(A, evaluate=True) > 2
```

I get the result I expect. If I instead run

```python
A-E(A, evaluate=False) > 2
```

I get the surprising error 
```
/usr/local/lib/python3.7/dist-packages/sympy/core/relational.py in __new__(cls, lhs, rhs, **options)
    698             for me in (lhs, rhs):
    699                 if me.is_extended_real is False:
--> 700                     raise TypeError("Invalid comparison of non-real %s" % me)
    701                 if me is S.NaN:
    702                     raise TypeError("Invalid NaN comparison")

TypeError: Invalid comparison of non-real a - Expectation(a)
```
