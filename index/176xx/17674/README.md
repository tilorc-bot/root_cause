# 17674: Sphinx doesn't pull in __init__ docstrings when there is also a class docstring

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17674](https://github.com/sympy/sympy/issues/17674) |
| **State** | open |
| **Labels** | `Documentation`, `GSoD` |
| **Opened** | 2019-09-30 |
| **Updated** | 2020-06-03 |

## Body

See https://docs.sympy.org/dev/modules/physics/continuum_mechanics/beam.html#sympy.physics.continuum_mechanics.beam.Beam, which is documented here https://github.com/sympy/sympy/blob/2a4ce49fb5cc81c4529584318f008bf5b1652640/sympy/physics/continuum_mechanics/beam.py.

Beam has a class docstring and an `__init__` docstring, but Sphinx isn't pulling in the `__init__` docstring. 

@sympy/gsod 
