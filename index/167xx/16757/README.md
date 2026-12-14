# 16757: Need a new class for physical constants and variable, separate from Quantity.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16757](https://github.com/sympy/sympy/issues/16757) |
| **State** | open |
| **Labels** | `Enhancement`, `physics.units` |
| **Opened** | 2019-04-30 |
| **Updated** | 2021-09-02 |

## Body

The current class `Quantity` is well suited to represent units, but due to its limitations, it is not so good for physical constants and especially variables, which can be positive or negative.

@jirikuncar and I created a sympy-based system to deal with physical variables and equations here: https://github.com/environmentalscience/essm

We originally used `Quantity` to represent physical constants and variables, but we ran into all sorts of problems. Now we base our `Variable` class on `Symbol` and consider quantities just as units. Works like a charm. Perhaps this could be merged into sympy at some point. I think everything would be a lot clearer if we used the current `Quantity` for units and a separate `Variable` for physical constants. Then there would be no point in defining different quantities with the same dimension and scale factor, leading to problems such as described e.g. in #14595, #14374, #14596, #13267, #14374, ...
