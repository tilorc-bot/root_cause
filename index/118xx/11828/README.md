# 11828: New Integral Properties - Nonelementary

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11828](https://github.com/sympy/sympy/issues/11828) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2016-11-08 |
| **Updated** | 2019-03-13 |

## Body

Hi all, well, in the time i use this, i found when we do ```.doit()```, with all this type of integrals Sympy try recalc it again ad again.., so the idea is make a new properties to avoid this, and id the properties is true return the integral without do anything else.

I think the ideal would be something like this:

```
>>> a = Integral(E**(-t**2))
Integral(exp(-t**2), t)
>>> srepr(a)
"Integral(exp(Mul(Integer(-1), Pow(Symbol('t'), Integer(2)))), Tuple(Symbol('t')))"
>>> a.doit()
Integral(exp(-t**2), t)
>>> srepr(a)
"Integral(exp(Mul(Integer(-1), Pow(Symbol('t'), Integer(2)))), Tuple(Symbol('t')), nonelementary=True)"
```

Thx. Cya.
