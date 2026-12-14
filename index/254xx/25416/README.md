# 25416: `eV` to `nm` conversion and equivalents

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25416](https://github.com/sympy/sympy/issues/25416) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-07-24 |
| **Updated** | 2023-10-19 |

## Body

I can't find a way to do such conversion natively within sympy. Would this involve having a new `UnitSystem` or some predefined conversion rules?

The only way I could find is to manually convert it like:
```python
from sympy.physics.units import Quantity
from sympy.physics import units

E = 2 * units.eV
wave_length = units.planck * units.c / E
units.convert_to(wave_length, units.nm) / units.nm
```
