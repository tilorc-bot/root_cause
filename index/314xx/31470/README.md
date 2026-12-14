# 31470: vector_integrate: flux orientation ignores the order of the parameters when bounds depend on each other

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31470](https://github.com/sympy/sympy/issues/31470) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-01 |
| **Updated** | 2026-12-06 |

## Body

For a flux integral over a `ParametricRegion`, `vector_integrate` normally takes the orientation from the order of the parameters. For a square, `(x, y)` gives the normal `+k` and `(y, x)` gives `-k`:

```python
>>> from sympy.vector import CoordSys3D, ParametricRegion, vector_integrate
>>> from sympy.abc import x, y
>>> C = CoordSys3D('C')
>>> vector_integrate(C.k, ParametricRegion((x, y), (x, 0, 1), (y, 0, 1)))
1
>>> vector_integrate(C.k, ParametricRegion((x, y), (y, 0, 1), (x, 0, 1)))
-1
```

When the bounds of one parameter depend on the other, the order of the parameters makes no difference. The orientation is set by which bounds depend on which:

```python
>>> vector_integrate(C.k, ParametricRegion((x, y), (x, 0, 1), (y, 0, 1 - x)))
-1/2
>>> vector_integrate(C.k, ParametricRegion((x, y), (y, 0, 1 - x), (x, 0, 1)))
-1/2
>>> vector_integrate(C.k, ParametricRegion((x, y), (x, 0, 1 - y), (y, 0, 1)))
1/2
```

So a triangle with the parameters `(x, y)` gets the normal `-k`, while a square with the same parameters gets `+k`.

The surface branch of `ParametricIntegral.__new__` takes `u, v` for `r_u.cross(r_v)` from `_bounds_case`, which returns the order of integration. Without dependent bounds that is the order of the parameters, but with dependent bounds it comes from a topological sort.

This was raised on the mailing list in 2021 (https://www.mail-archive.com/sympy@googlegroups.com/msg36199.html), where the conclusion was that the order of the parameters should decide the orientation. One way to do that is to compute the normal from `parametricregion.parameters` and use `_bounds_case` only for the order of integration. That would change `test_parametric_surfaceintegrals`, which asserts that `triangle1` and `triangle2` give the same flux, so I'd like to check first that this is the behavior we want.

I used Claude Code (Claude Opus 5.5) to find the cause and to draft this issue.

