# 24833: Dealing with acceleration dependent loads in KanesMethod

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24833](https://github.com/sympy/sympy/issues/24833) |
| **State** | open |
| **Labels** | `physics.mechanics` |
| **Opened** | 2023-03-03 |
| **Updated** | 2024-02-17 |

## Body

As pointed out in #24792 we currently assume that loads do not depend on the accelerations and if the actually do that they end up in the forcing vector. However it is possible that loads depend on the acceleration or even on the jerk (the derivative of the acceleration). This raises the question how we should manage such situations?
