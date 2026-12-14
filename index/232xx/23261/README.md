# 23261: `physics.units`: Natural unit system does not specify a dimension system.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23261](https://github.com/sympy/sympy/issues/23261) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2022-03-20 |
| **Updated** | 2022-04-03 |

## Body

The definition of the natural unit system is missing the `dimension_system` argument. This prevents stuff like this from working:

```python3
natural.get_dimensional_expr(expr)
```

`_natural_dim` is already defined in the module.

It simply needs to become
```python3
natural = UnitSystem(base_units=(hbar, eV, c), units=units, name="Natural system", dimension_system=_natural_dim)
```

Should be a very easy fix.
