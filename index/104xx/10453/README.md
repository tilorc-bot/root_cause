# 10453: integrate return wrong answer (inverse trigonometric functions).

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10453](https://github.com/sympy/sympy/issues/10453) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2016-01-24 |
| **Updated** | 2018-02-06 |

## Body

```
>>>c = symbols('c')
>>> print (integrate(1 / (c**2 - x ** 2)**(1/2), x))
Piecewise((-0.564189583547756*I*sqrt(pi)*acosh(x/c), Abs(x**2/c**2) > 1), (0.564189583547756*sqrt(pi)*asin(x/c), True))
>>> sympy.__version__
0.7.7.dev
```

answer should be 

```
Piecewise((-I*acosh(x/c), Abs(x**2/c**2) > 1), (asin(x/c), True))
```

