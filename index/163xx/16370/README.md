# 16370: Subs can't handle (x**3).subs(x**2,x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16370](https://github.com/sympy/sympy/issues/16370) |
| **State** | open |
| **Labels** | `assumptions`, `core` |
| **Opened** | 2019-03-21 |
| **Updated** | 2020-02-09 |

## Body

```python
>>> x = Symbol('x')
>>> (x**10).subs(x**2,x)  # can handle divisible powers
x**5
>>> (x**3).subs(x**2,x) # can't handle non-divisible powers
x**3
>>> (10*x).subs(2*x,x) # similar is the case with coefficients
5*x
>>> (9*x).subs(2*x,x) # fails
9*x
```

Not sure if this is how it's supposed to work.

also, Note-

```python
>>> (x**3).subs(x,x**0.5) # evaluates just fine
x**1.5
```
