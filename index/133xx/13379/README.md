# 13379: sympy.physics.units documentation doesn't list supported units 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13379](https://github.com/sympy/sympy/issues/13379) |
| **State** | open |
| **Labels** | `Documentation`, `physics.units` |
| **Opened** | 2017-10-02 |
| **Updated** | 2021-06-17 |

## Body

I'm wondering whether sympy.physics.units supports degree Celsius as temperature units, but there is no documentation of units that sympy supports in http://docs.sympy.org/latest/modules/physics/units/index.html , so I have no idea whether sympy supports degree Celsius. Compare it to [Pint](https://pint.readthedocs.io/en/latest/) where they have a complete documentation of supported units: https://github.com/hgrecco/pint/blob/master/pint/default_en.txt 

The problem is that Pint units is not supported in Sympy calculations, and Pint doesn't have nice Latex equation output
