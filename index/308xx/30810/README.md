# 30810: units: astronomical_unit, nautical_mile and torr differ from their exact definitions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30810](https://github.com/sympy/sympy/issues/30810) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-23 |
| **Updated** | 2026-10-25 |

## Body

Hi, thanks for sympy. While checking `sympy.physics.units` conversions against exact definitions, three came out slightly off:

| unit | sympy | definition | relative difference |
|---|---|---|---|
| `astronomical_unit` | 149597870691 m (`systems/si.py`) | 149597870700 m exactly (IAU 2012 Resolution B2) | 6e-11 |
| `nautical_mile` | `set_global_relative_scale_factor(6076, feet)` = 1851.9648 m (`definitions/unit_definitions.py`) | 1852 m exactly (international nautical mile) | 1.9e-5 |
| `torr` | alias of `mmHg` (`mmHg = torr = Quantity("mmHg")`), 133.322387415 Pa | 101325/760 Pa = 133.322368421 Pa | 1.4e-7 |

```python
>>> from sympy.physics.units import convert_to, nautical_mile, meter, torr, pascal
>>> convert_to(nautical_mile, meter)
1851.9648*meter
```

Possible fixes are `astronomical_unit` = `149597870700*meter`, `nmi.set_global_relative_scale_factor(1852, meter)`, and a separate `torr` Quantity with scale factor `atmosphere/760`.

I found this while testing [physverify](https://github.com/rcgiri-physics/physverify), a small verification tool I'm working on, against public codes. The tests and this write-up were done with help from an AI assistant; the numbers come from actually running the code.

