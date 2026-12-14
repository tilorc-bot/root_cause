# 29684: refine_Pow returns incorrect result for (x**a)**b in some cases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29684](https://github.com/sympy/sympy/issues/29684) |
| **State** | open |
| **Labels** | `Wrong Result`, `assumptions.refine` |
| **Opened** | 2026-04-13 |
| **Updated** | 2026-04-15 |

## Body

Related to #27888
In some cases, `refine_Pow` appears to give incorrect results for
`(x**a)**b`. For example,

```python
>>> x = Symbol('x')
>>> refine((x**3)**Rational(1,2), Q.real(x))
Abs(x)**(3/2)
```

However, when `x = -2`:

```python
>>> ((x**3)**Rational(1,2)).subs(x, -2)
2*sqrt(2)*I
>>> (Abs(x)**Rational(3,2)).subs(x, -2)
2*sqrt(2)
```
