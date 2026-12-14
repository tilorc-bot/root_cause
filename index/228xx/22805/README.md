# 22805: trigsimp triggers OOM killer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22805](https://github.com/sympy/sympy/issues/22805) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-01-06 |
| **Updated** | 2022-01-07 |

## Body

Here's an example that runs out of memory.  It seems to be dependent on the constants.
    
    from sympy import Symbol, sinh
    s = Symbol('s')
    e = sinh(12500000000 * s / 6698641270570837) / (1000 * s**2)
    e.trigsimp()


