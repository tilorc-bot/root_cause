# 25779: Abs() related solve() failed cases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25779](https://github.com/sympy/sympy/issues/25779) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2023-10-10 |
| **Updated** | 2023-11-23 |

## Body

sympy.solve() test case: 
```python
eq1 = Eq(Abs(-1/6 - a) - b, 0)
eq2 = Eq(Abs(5/6 - a) - b, 0)
solve((eq1, eq2), (a, b))
```
which raised `TypeError: Invalid NaN comparison`

A little digging into this issue:
For each equation, sympy first rewrite Abs with Piecewise here
https://github.com/sympy/sympy/blob/368eb0f483f2b4cd84dc0de3edc7abdc876d3d46/sympy/solvers/solvers.py#L1000-L1006 However, it produces `-b + Piecewise((a + 1/6, a >= -1/6), (-a - 1/6, True))` somehow with a True case in it, where in my oipinion the Piecewise should be `Piecewise((a + 1/6, a >= -1/6), (-a - 1/6, a < -1/6))`

this risk leads to solve failed here https://github.com/sympy/sympy/blob/368eb0f483f2b4cd84dc0de3edc7abdc876d3d46/sympy/solvers/solvers.py#L1965-L1968, which produces `soln = Piecewise((5/6 - b, b > 0), (nan, True))` with a nan in it. 
Then finally when substituting the above intermediate results to the other equation, the nan cannot be evaluated to bool raising the error. 

Aside from this issue, following cases also occured to me:
```python
x = Symbol('x', real=True)
eq1 = Eq(Abs(x), 0)
solve(eq1, x) # pass

eq2 = Eq(Abs(sqrt(x)), 0)
solve(eq2, x) # failed

eq3 = Eq(Abs(4 + 1 / (4 * x)), 0)
solve(eq3, x) # failed

eq4 = Eq(Abs(x**2 - 2*x), 4)
solve(eq4, x) # failed
```
which all raises NotImplementedError. I understand and accept the fact that intermediate results may have chances to be evaluated to complex, but is it possible to simply discard current solution and move on to processing next one rather than outright fail the whole evaluation?
