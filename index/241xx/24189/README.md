# 24189: solve doesn't handle systems of Piecewise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24189](https://github.com/sympy/sympy/issues/24189) |
| **State** | open |
| **Labels** | `solvers.inequalities`, `solvers.solve` |
| **Opened** | 2022-10-27 |
| **Updated** | 2022-10-28 |

## Body

Equations involving Abs are rewritten in terms of Piecewise by solve. Trying to solve multiple such equations leads to issues. See this [SO question](https://stackoverflow.com/questions/74224719/invalid-nan-comparison-for-system-of-abs-piecewise-equations-in-sympy) for an example and workaround.

Here is an example that raises the NaN error during the solving:
```python
>>> Piecewise((x,x>1),(nan,True)).subs(x,Piecewise((y,y>1),(Symbol('NAN'), True)))
Piecewise((Piecewise((y, y > 1), (NAN, True)), ITE(y > 1, y > 1, NAN > 1)), (nan, True))
```
The `NAN`, if replaced with `S.NaN` will generate an error in the ITE.
