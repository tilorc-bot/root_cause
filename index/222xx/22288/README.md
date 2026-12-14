# 22288: Deprecation: moving `bottom_up`, `use`, `walk`, and `*_traversal`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22288](https://github.com/sympy/sympy/issues/22288) |
| **State** | open |
| **Labels** | `Deprecation Removal` |
| **Opened** | 2021-10-15 |
| **Updated** | 2022-01-28 |

## Body

As part of code restructuring to improve the cyclic situation the following classes and functions are moved to `sympy.core.traversal`:

* `sympy.core.basic.preorder_traversal`
* `sympy.simplify.simplify.bottom_up`
* `sympy.simplify.simplify.walk`
* `sympy.simplify.traversaltools.use`
* `sympy.utilities.iterables.postorder_traversal`

The following function is moved to `sympy.interactive.traversal`:

* `sympy.utilities.iterables.interactive_traversal`

See #22206, #22323

