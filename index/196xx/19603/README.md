# 19603: Disambiguate modules in autofunction references in the docs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19603](https://github.com/sympy/sympy/issues/19603) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2020-06-20 |
| **Updated** | 2020-06-20 |

## Body

See #19568, #19551, sphinx-doc/sphinx#7841

The sphinx is build is fixed now but the question remains whether we should update all references to use the `::` syntax. Specifically in the sphinx docs in some situations with sphinx 3.1.1 we need to change something like this
```
    .. autoclass:: sympy.series.order.Order
```
to this
```
    .. autoclass:: sympy.series.order::Order
```
That example is fixed and all those that caused build failures are fixed.

Should we now apply that across all of the sphinx docs?

The style guide should be updated either to mandate using an explicit `::` to disambiguate references or at least to warn that this is sometimes necessary.
