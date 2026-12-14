# 27392: sympy.solvers.ode.ode.classify_ode check2 error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27392](https://github.com/sympy/sympy/issues/27392) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-12-22 |
| **Updated** | 2024-12-28 |

## Body

[1085](https://github.com/sympy/sympy/blob/b4ce69ad5d40e4e545614b6c76ca9b0be0b98f0b/sympy/solvers/ode/ode.py#L1085):              `check2 = (check1.diff(x)).subs({x: point, y: value})`


should be replaced by,


`check2 = (check.diff(x)).subs({x: point, y: value})`

