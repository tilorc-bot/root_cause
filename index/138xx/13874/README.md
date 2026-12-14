# 13874: Discrepancies in find_unit 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13874](https://github.com/sympy/sympy/issues/13874) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2018-01-09 |
| **Updated** | 2019-02-27 |

## Body

Consider the following examples:
``` 
>>> from sympy.physics import units as u
>>> u.find_unit('charge')
    ['C', 'coulomb', 'coulombs', 'planck_charge'] # correct
>>> u.find_unit("ampere")
    ['ampere', 'amperes'] # partially correct, should also include 'A' and planck_current, similar to above
>>> u.find_unit('volt')
    ['volt', 'volts', 'electronvolt', 'electronvolts', 'planck_voltage'] # partially correct 
```

  
