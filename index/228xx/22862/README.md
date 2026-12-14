# 22862: Problem with separable differential equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22862](https://github.com/sympy/sympy/issues/22862) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2022-01-14 |
| **Updated** | 2022-01-19 |

## Body

SymPy can't solve without hints simple separable DE `y ** 2 * y' = sqrt(y)`
```
x = symbols("x")
y = Function("y")(x)
y_ = Derivative(y, x)
ode = Eq(y ** 2 * y_, sqrt(y))
dsolve(ode, y)
```
But it can be solved successfully with `hint="separable"` or using option `simplify=False`.
For this equation `classify_ode` returns following hints: 
```
('factorable',
 'separable',
 '1st_exact',
 'Bernoulli',
 '1st_power_series',
 'lie_group',
 'separable_Integral',
 '1st_exact_Integral',
 'Bernoulli_Integral')
```
Problem with `factorable` hint?
