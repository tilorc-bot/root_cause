# 11656: Solve: If the symbol don't depends of the system don't is returned

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11656](https://github.com/sympy/sympy/issues/11656) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2016-09-26 |
| **Updated** | 2019-03-13 |

## Body

Hi, basically in automated process can happen we request a symbol but don't exist in the system, in that case the symbol should return the `UniversalSet()`, if the system don't depends of the symbol it can takes any value.

```
>>> solve([Eq(x+y,1), Eq(x-y,1)], [x, y, z])
{x: 1, y: 0}
```

to

```
>>> solve([Eq(x+y,1), Eq(x-y,1)], [x, y, z])
{x: 1, y: 0, z: UniversalSet()}
```

This is very important, can be confuse the solutions with https://github.com/sympy/sympy/issues/11658

Thx. Cya.

