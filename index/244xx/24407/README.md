# 24407: Unrelated problem in physics.units

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24407](https://github.com/sympy/sympy/issues/24407) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2022-12-20 |
| **Updated** | 2024-02-08 |

## Body

``` python 
from sympy.physics.units import convert_to
from sympy.physics.units.systems.cgs import cgs_gauss
from sympy.physics.units.definitions.unit_definitions import  coulomb,  erg, volt, joule, meter, newton, statvolt
from sympy.physics.units.definitions.unit_definitions import statcoulomb as esu

print(convert_to(volt, joule/coulomb)) 
# it gives joule/coulomb

print(convert_to(volt/meter, newton/coulomb)) 
# it gives newton/coulomb

print(convert_to(statvolt, erg/esu)) 
# but it gives statvolt


