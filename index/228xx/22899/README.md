# 22899: Possible problem with simplifying sinh and cosh functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22899](https://github.com/sympy/sympy/issues/22899) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2022-01-21 |
| **Updated** | 2022-01-22 |

## Body

It's not clear to me if the issue seems to be with the package EinsteinPy or with SymPy itself.

I am unable to evaluate the Ricci and Einstein tensors for a specific metric. The same error occurs in the following notebooks:

https://github.com/GeoffCope/General_Relativity_Python/blob/main/EhlersKundtRosenMetric.ipynb

https://github.com/GeoffCope/General_Relativity_Python/blob/main/Distinct_family_of%20colliding_gravitational_waves_in_general_relativity_by_Halilsoy.ipynb

A simpler case of the above metric does work as long as it doesn't involve the hyperbolic sin and cos:

https://github.com/GeoffCope/General_Relativity_Python/blob/main/Bell_Szekeres_Solution_and_Related_Solutions_of_the_Einstein_Maxwell_Equations_Barrabes_Hogan.ipynb
