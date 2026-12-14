# 11725: Rewrite release script

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11725](https://github.com/sympy/sympy/issues/11725) |
| **State** | open |
| **Labels** | `Releasing` |
| **Opened** | 2016-10-14 |
| **Updated** | 2016-10-14 |

## Body

The release script could use some rewriting. The things it does now work, but it has some issues:
- It uses fabric, which is Python 2 only.
- It provisions a VM that only has Python 2. 

We should rewrite it with something that supports Python 3, both on the VM and for the user. It may also be better to use Docker than Vagrant. 

