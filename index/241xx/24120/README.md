# 24120: Duplicates of Wigner D matrices defined in different modules

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24120](https://github.com/sympy/sympy/issues/24120) |
| **State** | open |
| **Labels** | `physics`, `physics.quantum` |
| **Opened** | 2022-10-06 |
| **Updated** | 2022-10-08 |

## Body

The Wigner D matrices are defined in the sympy.physics.quantum submodule under spin.py but also in the wigner.py submodule in sympy.physics. I think the function defined in spin.py is more compatible with the rest of the programs defined in the physics module, so it might be worthwhile to just deprecate the version defined in wigner.py. What does everyone else think?
