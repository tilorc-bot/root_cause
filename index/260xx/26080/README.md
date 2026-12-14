# 26080: Solve should return `[{}]` to represent equations solved by any possible values

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26080](https://github.com/sympy/sympy/issues/26080) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2024-01-15 |
| **Updated** | 2024-01-15 |

## Body

When `solve` finds an underdetermined solution set it returns parametrised solutions with potentially some variables omitted:
```python
In [6]: solve([x**2 - y, z], [x, y, z], dict=True)
Out[6]: [{x: -√y, z: 0}, {x: √y, z: 0}]
```
Here no value is given for `y` in the dict and `y` is instead used as a parameter in the value for `x`. As a boolean statement the return value can be understood as:
```python
(x = -sqrt(y) AND x = 0) OR (x = sqrt(y) AND z = 0)
```
Using these dicts for a substitution has the effect of eliminating some variables from the expression:
```python
In [7]: s1, s2 = solve([x**2 - y, z], [x, y, z], dict=True)

In [8]: Tuple(x, y, z).subs(s1)
Out[8]: (-√y, y, 0)

In [9]: Tuple(x, y, z).subs(s2)
Out[9]: (√y, y, 0)
```
These expressions are still parametrised by `y` whose value was unconstrained besides its relationship with `x`.

Now consider what happens when there are no equations or the equations do not constrain any variables:
```python
In [1]: solve([x, y, z], [x, y, z], dict=True)
Out[1]: [{x: 0, y: 0, z: 0}]

In [2]: solve([x, y], [x, y, z], dict=True)
Out[2]: [{x: 0, y: 0}]

In [3]: solve([x], [x, y, z], dict=True)
Out[3]: [{x: 0}]

In [4]: solve([], [x, y, z], dict=True)
Out[4]: []
```
The last case here should return `[{}]` representing the fact that there is a solution but it includes any possible values of the unknowns `x`, `y` and `z`:
```python
In [10]: [Tuple(x, y, z).subs(s) for s in solve([x, y, z], [x, y, z], dict=True)]
Out[10]: [(0, 0, 0)]

In [11]: [Tuple(x, y, z).subs(s) for s in solve([x, y], [x, y, z], dict=True)]
Out[11]: [(0, 0, z)]

In [12]: [Tuple(x, y, z).subs(s) for s in solve([x], [x, y, z], dict=True)]
Out[12]: [(0, y, z)]

In [13]: [Tuple(x, y, z).subs(s) for s in solve([], [x, y, z], dict=True)]
Out[13]: []
```
The final result `Out[13]` should be `[(x, y, z)]`.
