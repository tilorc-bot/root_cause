# 19320: [Discussion] Representing Vector Integrals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19320](https://github.com/sympy/sympy/issues/19320) |
| **State** | open |
| **Labels** | `GSoC`, `vector` |
| **Opened** | 2020-05-15 |
| **Updated** | 2020-06-12 |

## Body

The Vector module does not have support to perform integration of vector/scalar fields over curves, surfaces, and volume.

`Integral` class represents integration over variables. It cannot handle Vector integrals. We need to implement subclasses of  `Integral`.

Also, go through [sympy/vector](https://gitter.im/sympy/vector) gitter room.
