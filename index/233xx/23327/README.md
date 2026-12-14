# 23327: document solver difference in treatment of single equation vs system of 1 equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23327](https://github.com/sympy/sympy/issues/23327) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2022-04-07 |
| **Updated** | 2022-04-07 |

## Body

When there is a single equation and many symbols are specified, `solve` will attempt a undetermined coefficients solution or else attempt to find a set of values that will make the equation equal to 0 (`minsolve_poly`, I believe). When solved as a 1-equation system, a solution for a single variable is returned. This difference should be made clear in documentation/tutorial.
```python
>>> solve([a17*z21 + a18*z22 - b2], {a17, b2, z22, z21} ,dict=1)  # single-equation *system*
[{a17: -(a18*z22 - b2)/z21}]
>>> solve(a17*z21 + a18*z22 - b2, {a17, b2, z22, z21} ,dict=1)  # single equation
[{z22: 0, a17: b2/z21}]  <---- notice that z22 = 0 is included
```
