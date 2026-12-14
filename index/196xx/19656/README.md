# 19656: dsolve((eq1, eq2)) AttributeError: 'list' object has no attribute 'func'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19656](https://github.com/sympy/sympy/issues/19656) |
| **State** | open |
| **Labels** | `solvers.dsolve`, `solvers.dsolve.system` |
| **Opened** | 2020-06-27 |
| **Updated** | 2021-04-06 |

## Body

```python
Python 3.8.2 (default, Feb 26 2020, 15:09:34)
[GCC 8.3.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from sympy import *
>>> x, y = symbols("x y", cls=Function)
>>> t = Symbol("t")
>>> x(t), y(t)
(x(t), y(t))
>>> eq1 = Eq(-5*y(t).diff(t)+(Rational(5, 2))*x(t).diff(t)+(Rational(1, 2)), y(t).diff(t))
>>> eq2 = Eq(-(Rational(8, 5))*y(t).diff(t)+(Rational(83, 100))*x(t).diff(t)+(Rational(4, 25)), x(t).diff(t))
>>> dsolve((eq1, eq2))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/local/lib/python3.8/site-packages/sympy/solvers/ode/ode.py", line 575, in dsolve
    match = classify_sysode(eq, func)
  File "/usr/local/lib/python3.8/site-packages/sympy/solvers/ode/ode.py", line 1956, in classify_sysode
    type_of_equation = check_linear_2eq_order1(eq, funcs, func_coef)
  File "/usr/local/lib/python3.8/site-packages/sympy/solvers/ode/ode.py", line 1996, in check_linear_2eq_order1
    x = func[0].func
AttributeError: 'list' object has no attribute 'func'
```
