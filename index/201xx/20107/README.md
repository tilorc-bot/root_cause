# 20107: Unsolved System Nonlinear_2eq_order1_type3

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20107](https://github.com/sympy/sympy/issues/20107) |
| **State** | open |
| **Labels** | `solvers.dsolve`, `solvers.dsolve.system` |
| **Opened** | 2020-09-18 |
| **Updated** | 2025-12-05 |

## Body

I was unable to solve a system of two nonlinear ODEs, falling in the type 3 solution category.

```
>>> eq1=Eq(f(x).diff(x),km1*g(x)*(g(x)+a1)-k1*f(x)*f(x))
>>> eq2=Eq(g(x).diff(x),-km1*g(x)*(g(x)+a1)+k1*f(x)*f(x))
>>> soln=dsolve((eq1,eq2))
```
I first ran into a type error that I provisionally addressed with the changes suggested in #13060. After making that change, I  was returned with the following output:

```
raise NotImplementedError('\n'.join([msg, not_impl_msg % f]))
NotImplementedError: multiple generators [log(-4*C1**2*k1*km1*sqrt(1/(4*C1**2*k1*km1 + 4*C1*a1*k1*km1 + a1**2*km1**2))/(2*k1 - 2*km1) - 4*C1*a1*k1*km1*sqrt(1/(4*C1**2*k1*km1 + 4*C1*a1*k1*km1 + a1**2*km1**2))/(2*k1 - 2*km1) + 2*C1*km1/(2*k1 - 2*km1) - a1**2*km1**2*sqrt(1/(4*C1**2*k1*km1 + 4*C1*a1*k1*km1 + a1**2*km1**2))/(2*k1 - 2*km1) + a1*km1/(2*k1 - 2*km1) + u), log(4*C1**2*k1*km1*sqrt(1/(4*C1**2*k1*km1 + 4*C1*a1*k1*km1 + a1**2*km1**2))/(2*k1 - 2*km1) + 4*C1*a1*k1*km1*sqrt(1/(4*C1**2*k1*km1 + 4*C1*a1*k1*km1 + a1**2*km1**2))/(2*k1 - 2*km1) + 2*C1*km1/(2*k1 - 2*km1) + a1**2*km1**2*sqrt(1/(4*C1**2*k1*km1 + 4*C1*a1*k1*km1 + a1**2*km1**2))/(2*k1 - 2*km1) + a1*km1/(2*k1 - 2*km1) + u)]
No algorithms are implemented to solve equation -C2 - x - sqrt(1/(km1*(4*C1**2*k1 + 4*C1*a1*k1 + a1**2*km1)))*log(u + (-4*C1**2*k1*km1*sqrt(1/(km1*(4*C1**2*k1 + 4*C1*a1*k1 + a1**2*km1))) - 4*C1*a1*k1*km1*sqrt(1/(km1*(4*C1**2*k1 + 4*C1*a1*k1 + a1**2*km1))) + 2*C1*km1 - a1**2*km1**2*sqrt(1/(km1*(4*C1**2*k1 + 4*C1*a1*k1 + a1**2*km1))) + a1*km1)/(2*k1 - 2*km1)) + sqrt(1/(km1*(4*C1**2*k1 + 4*C1*a1*k1 + a1**2*km1)))*log(u + (4*C1**2*k1*km1*sqrt(1/(km1*(4*C1**2*k1 + 4*C1*a1*k1 + a1**2*km1))) + 4*C1*a1*k1*km1*sqrt(1/(km1*(4*C1**2*k1 + 4*C1*a1*k1 + a1**2*km1))) + 2*C1*km1 + a1**2*km1**2*sqrt(1/(km1*(4*C1**2*k1 + 4*C1*a1*k1 + a1**2*km1))) + a1*km1)/(2*k1 - 2*km1))
```
Not sure how to interpret the output and whether there's a semimanual way to move the solution forward.
