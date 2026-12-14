# 19231: get_dimensional_dependencies cannot be called on Dimension object.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19231](https://github.com/sympy/sympy/issues/19231) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2020-04-30 |
| **Updated** | 2020-05-03 |

## Body

So far it is only possible to get_dimensional_depencencies on some objects. As discussed on gitter this is not possible for the Dimension Object, as shown in the example below:

`from sympy.physics.units import length, mass, acceleration, force, time
from sympy.physics.units.systems.si import dimsys_SI
dimsys_SI.get_dimensional_dependencies(Dimension(mass*length*time**-2))

.... AttributeError: 'NoneType' object has no attribute 'items'`

