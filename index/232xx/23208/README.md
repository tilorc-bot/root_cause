# 23208: Inconsistency between dimension system and unit system in mass

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23208](https://github.com/sympy/sympy/issues/23208) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2022-03-04 |
| **Updated** | 2022-03-09 |

## Body

There is an inconsistency in the units package.

```python
from sympy.physics.units import Quantity, gram, mass
from sympy.physics.units.systems.si import SI

w = Quantity("Weight", "W")

SI.set_quantity_dimension(w, mass)
SI.set_quantity_scale_factor(w, 5.3 * gram)

w.convert_to(SI._base_units)
SI.get_quantity_scale_factor(w)
```

`w.convert_to(SI._base_units)` returns `0.0053*kilogram`
whereas `SI.get_quantitiy_scale_factor` returns `5.3`

This issue arises because SI mass base unit is set to kilogram whereas the dimension_system is set to gram.
While this is technically no error, it still might lead to problems, when scale factors are extracted for separate computations.

Is there a reason why both systems use different base units for masses?
