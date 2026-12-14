# 9046: Coordinate system class in vector module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9046](https://github.com/sympy/sympy/issues/9046) |
| **State** | open |
| **Labels** | `Enhancement`, `vector` |
| **Opened** | 2015-02-23 |
| **Updated** | 2019-03-22 |

## Body

Considering the class `CoordSysCartesian`, does it make sense to apply the following edit?
- Create a class `CoordSysVect`
- this class shall have both `__new__` and `__call__` methods
- The current `CoordSysCartesian` has to be an instance of `CoordSysVect`.
- The current function `__new__` of `CoordSysCartesian` would become the `__call__` in `CoordSysVect` creating a `CoordSysOriented` object.

In this way, all coordinate systems would be represented by only two classes, the parameters in their constructors containing all information to uniquely identify them.

