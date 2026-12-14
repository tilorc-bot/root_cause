# 7871: Takes almost Infinite time in solving ordinary differential equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7871](https://github.com/sympy/sympy/issues/7871) |
| **State** | open |
| **Labels** | `solvers.dsolve`, `solvers.dsolve.system` |
| **Opened** | 2014-08-14 |
| **Updated** | 2020-03-05 |

## Body

There are some single equations ODEs, I encountered while solving non-linear system of Ordinary Differential Equations, which are classified under either '1st_power_series' or 'lie_group' but just run for infinite time without returning any solutions. Since it returns nothing, neither giving any error nor returning any solutions. It is difficult to jump to any conclusions but IMO these methods are not fast enough to return solution in given time frame. So, there might be some methods which can solve these equations in small time.
The list of equations I got through are

```
Derivative(x(t), t) - (-3*t**2 + 5*(C1/5 - 3*t/5 - 4*x(t)/5)**2)/(4*t**2 - 5*t - 5*x(t)**2)
Derivative(x(t), t) - (-5*(C1/4 - 5*t/4 - 3*x(t)/4)**2 + 4*x(t)**2 - 5*x(t))/(-4*t**2 + 3*(C1/4 - 5*t/4 - 3*x(t)/4)**2 + 3*x(t))
Derivative(x(t), t) - (5*t**2 - 3*(C1/3 - 5*t/3 - 4*x(t)/3)**2)/(C1 - 4*t**2 - 5*t + 3*x(t)**2 - 4*x(t))
Derivative(x(t), t) - (3*t*(C1/3 - 4*t/3 - 5*x(t)/3) - 4*x(t)/(C1/3 - 4*t/3 - 5*x(t)/3))/(-3*(C1/3 - 4*t/3 - 5*x(t)/3)**2 + 5*x(t)/(C1/3 - 4*t/3 - 5*x(t)/3))
Derivative(x(t), t) - (3*t*(C1/4 - 3*t/4 - 5*x(t)/4) - 4*x(t)/t)/(4*t**2 - 5*t*(C1/4 - 3*t/4 - 5*x(t)/4))
Derivative(x(t), t) - (-3*t**2 + 5*(C1/5 - 3*t/5 - 4*x(t)/5)/t)/(4*t**2 - 5*t*x(t))
Derivative(x(t), t) - (-5*(C1/4 - 5*t/4 - 3*x(t)/4)*x(t) + 4*x(t)**2)/(-4*t/x(t) + 3*(C1/4 - 5*t/4 - 3*x(t)/4)*x(t))
Derivative(x(t), t) - (5*t/(C1/3 - 5*t/3 - 4*x(t)/3) - 3*(C1/3 - 5*t/3 - 4*x(t)/3)**2)/(-4*t/(C1/3 - 5*t/3 - 4*x(t)/3) + 3*(C1/3 - 5*t/3 - 4*x(t)/3)*x(t))

Derivative(x(t), t) - (-5*t**2 + 4*x(t)**2 - 5*x(t))*x(t)/(t*(-3*x(t)**2 + 5*t**40*x(t)**30/C1**10))
Derivative(x(t), t) - (3*t**2 - 4*x(t)**2 + 3*t**12*x(t)**15/C1**3)*x(t)/(t*(5*x(t)**2 - 3*t**24*x(t)**30/C1**6))
Derivative(x(t), t) - (3*t - 4*x(t)**2 + 3*t**24*x(t)**40/C1**8)*x(t)/(t*(4*t**2 - 5*t - 5*t**24*x(t)**40/C1**8))
Derivative(x(t), t) - (-3*t**2 + 5*t**30*x(t)**40/C1**10)*x(t)/(t*(4*t**2 - 5*t - 5*x(t)**2))
Derivative(x(t), t) - (4*x(t)**2 - 5*x(t) - 5*t**40*x(t)**24/C1**8)*x(t)/(t*(-4*t**2 + 3*x(t) + 3*t**40*x(t)**24/C1**8))
Derivative(x(t), t) - (5*t**2 - 3*t**30*x(t)**24/C1**6)*x(t)/(t*(-4*t**2 + 3*x(t)**2 + 3*t**15*x(t)**12/C1**3))

Derivative(x(t), t) - (4*t*x(t)**2 - 5*(t**2 + x(t))*sqrt(C1/5 - 4*t**2/5 - 3*x(t)**2/5))/(5*(C1/5 - 4*t**2/5 - 3*x(t)**2/5)**(3/2) - 3*x(t)**3)
Derivative(x(t), t) - (-4*t*x(t)**2 + 3*(t**2 + sqrt(C1/3 - 4*t**2/3 - 5*x(t)**2/3))*sqrt(C1/3 - 4*t**2/3 - 5*x(t)**2/3))/(-3*(C1/3 - 4*t**2/3 - 5*x(t)**2/3)**(3/2) + 5*x(t)**3)
Derivative(x(t), t) - (3*t*(C1/4 - 3*t**2/4 + t - 5*x(t)**2/4) - 4*sqrt(C1/4 - 3*t**2/4 - 5*x(t)**2/4)*x(t)**2)/(4*t**2*sqrt(C1/4 - 3*t**2/4 - 5*x(t)**2/4) - 5*(C1/4 - 3*t**2/4 + t - 5*x(t)**2/4)*x(t))
Derivative(x(t), t) - (-3*t**3 + 5*(C1/5 - 3*t**2/5 - 4*x(t)**2/5)**(3/2))/(4*t**2*x(t) - 5*(t + x(t)**2)*sqrt(C1/5 - 3*t**2/5 - 4*x(t)**2/5))
Derivative(x(t), t) - (-5*t*(C1/4 - 5*t**2/4 - 3*x(t)**2/4 + x(t)) + 4*sqrt(C1/4 - 5*t**2/4 - 3*x(t)**2/4)*x(t)**2)/(-4*t**2*sqrt(C1/4 - 5*t**2/4 - 3*x(t)**2/4) + 3*(C1/4 - 5*t**2/4 - 3*x(t)**2/4 + x(t))*x(t))
Derivative(x(t), t) - (5*t**3 - 3*(C1/3 - 5*t**2/3 - 4*x(t)**2/3)**(3/2))/(-4*t**2*x(t) + 3*(sqrt(C1/3 - 5*t**2/3 - 4*x(t)**2/3) + x(t)**2)*sqrt(C1/3 - 5*t**2/3 - 4*x(t)**2/3))
```

There are still lot more but these are one I got while trying to solve `nonlinear_3eq_order1_type3`, `nonlinear_3eq_order1_type4`, `nonlinear_3eq_order1_type5`.

