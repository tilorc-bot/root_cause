# 16265: performance issue with random.shuffle call in assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16265](https://github.com/sympy/sympy/issues/16265) |
| **State** | open |
| **Labels** | `Performance`, `assumptions`, `core` |
| **Opened** | 2019-03-15 |
| **Updated** | 2021-10-02 |

## Body

In the core assumptions code, there is a call to `random.shuffle`. This was added in ba6e49fa0b7. https://github.com/sympy/sympy/blob/ce64896148f965a117619143aac2c320f7bd3a68/sympy/core/assumptions.py#L298

In trying to profile https://github.com/sympy/sympy/issues/16249, I found that it causes serious slowdowns. In master, with `x = symbols('x:50')` takes 2.3 seconds, but commenting out the shuffle line, it takes 1.75 seconds. The rest of the time is taken from other things, but this is appears to be a serious slowdown, since it's a core part of SymPy that is called many times. 

CC @smichr 

