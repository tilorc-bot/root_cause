# 13632: Live example fails to import sympy.vector.CoordSys3D

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13632](https://github.com/sympy/sympy/issues/13632) |
| **State** | open |
| **Labels** | `vector` |
| **Opened** | 2017-11-21 |
| **Updated** | 2019-02-27 |

## Body

I have been unable to import this on my own system, and the live examples [here](http://docs.sympy.org/latest/modules/vector/api/classes.html#coordsys3d) also fail with

`>>> from sympy.vector import CoordSys3D, gradient`
> Traceback (most recent call last):
>   File "<string>", line 1, in <module>
> ImportError: cannot import name CoordSys3D

I have also locally tried

`from sympy.vector.coordsysrect import CoordSys3D`

because the class documentation on the same web page indeed says that CoordSys3D is in the module sympy.vector.coordsysrect, not sympy.vector; but this also fails.

