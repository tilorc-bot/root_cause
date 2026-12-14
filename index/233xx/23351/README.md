# 23351: There isn't solution of the equation x^2*(2 - x)*y'' + 2*x*y' - 2*y = e^(-x)*x^2*(2 - x)^2 in sympy, but wolfram has

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23351](https://github.com/sympy/sympy/issues/23351) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2022-04-11 |
| **Updated** | 2022-04-13 |

## Body


Equation:
```
x^2*(2 - x)*y'' + 2*x*y' - 2*y = e^(-x)*x^2*(2 - x)^2
```

Sympy 1.10.1:

```python
Traceback (most recent call last):
  File "test_diffeq.py", line 14, in <module>
    sol = dsolve(eq, y(x))
  File "/home/kontrolnaya_rabota_ru/workenv/test_sympy_1101/lib/python3.8/site-packages/sympy/solvers/ode/ode.py", line 640, in dsolve
    return _helper_simplify(eq, hint, hints, simplify, ics=ics)
  File "/home/kontrolnaya_rabota_ru/workenv/test_sympy_1101/lib/python3.8/site-packages/sympy/solvers/ode/ode.py", line 669, in _helper_simplify
    sols = solvefunc.get_general_solution()
  File "/home/kontrolnaya_rabota_ru/workenv/test_sympy_1101/lib/python3.8/site-packages/sympy/solvers/ode/single.py", line 296, in get_general_solution
    return self._get_general_solution(simplify_flag=simplify)
  File "/home/kontrolnaya_rabota_ru/workenv/test_sympy_1101/lib/python3.8/site-packages/sympy/solvers/ode/single.py", line 920, in _get_general_solution
    raise NotImplementedError("The given ODE " + str(eq) + " cannot be solved by"
NotImplementedError: The given ODE Derivative(y(x), x) - (x**2*(x - 2)*exp(x)*Derivative(y(x), (x, 2)) + x**2*(x**2 - 4*x + 4) + 2*y(x)*exp(x))*exp(-x)/(2*x) cannot be solved by the factorable group method

```

Wolfram:
https://www.wolframalpha.com/input?i=x%5E2*%282+-+x%29*y%27%27+%2B+2*x*y%27+-+2*y+%3D+e%5E%28-x%29*x%5E2*%282+-+x%29%5E2
