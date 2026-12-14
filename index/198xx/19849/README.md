# 19849: Importing sympy.physics.quantum changes `adjoint.__name__`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19849](https://github.com/sympy/sympy/issues/19849) |
| **State** | open |
| **Labels** | `functions`, `physics.quantum` |
| **Opened** | 2020-07-27 |
| **Updated** | 2024-10-30 |

## Body

Importing modules should not affect the `__name__` of types not from that module, this is just confusing
```python
In [1]: from sympy import adjoint

In [2]: adjoint
Out[2]: adjoint

In [3]: import sympy.physics.quantum

In [4]: adjoint
Out[4]: Dagger
```
Caused by these lines:

https://github.com/sympy/sympy/blob/947756d0a3e64c354827a8b2db2bb3fcd0acc416/sympy/physics/quantum/dagger.py#L93-L94

Introduced in #1158, cc @jrioux
