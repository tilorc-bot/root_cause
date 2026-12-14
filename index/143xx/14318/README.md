# 14318: Units: remove dimension and scale factor from the definition of Quantity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14318](https://github.com/sympy/sympy/issues/14318) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2018-02-24 |
| **Updated** | 2018-08-14 |

## Body

Currently `Quantity` is constructed as `Quantity(name, dimension, scale_factor, abbrev)`.

The problem: **dimensions** are **not** an **absolute** association to a quantity. For example:

- in natural units length and time are the same dimension (so you can sum meters and seconds).
- SI and cgs units have different dimensions for the same quantities.

At this point a problem arises for scale factor as well: while it is always true that `kilometer / meter == 1000`, some other quantities may have a relative scale factor or not depending on which unit system is currently being used.

You need to handle this somewhere else than in the definition of `Quantity`. I would suggest to move the definitions of relative scale factors and dimensions for `Quantity` objects in the `UnitSystem` objects.
