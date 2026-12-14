# 17225: subs in expression with leading Rational and Add

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17225](https://github.com/sympy/sympy/issues/17225) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-07-19 |
| **Updated** | 2019-07-21 |

## Body

An issue was raised [here](https://stackoverflow.com/questions/57073117/collect-and-substitute-terms-in-very-long-and-nested-expressions-with-sympy/57103599#57103599). This is the underlying problem, I believe:

fails Mul->t
```python
>>> factor_terms(7*(x + y)/z).subs((x+y)/z, t)
(7*x + 7*y)/z
```
Add->t ok
```python
>>> factor_terms(7*(x + y)/z).subs(x+y, t)
7*t/z
```
Mul->t succeeds if there is no leading Rational
```python
>>> factor_terms(t*(x + y)/z).subs((x+y)/z, t)
t**2
```

