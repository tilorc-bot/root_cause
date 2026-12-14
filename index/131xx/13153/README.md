# 13153: Dimensional contraction support

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13153](https://github.com/sympy/sympy/issues/13153) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2017-08-18 |
| **Updated** | 2019-03-01 |

## Body

Sometimes dimensions get contracted.

For example, when setting the speed of light to one, the spacial and temporal dimensions become the same (seconds can be converted to meters by using the speed of light value). Addition of length and time intervals should therefore be allowed (which is currently not allowed).

How would you implement a contraction API? And a de-contraction API to restore the physical constants?

Sample idea for API:
```python
>>> c = speed_of_light
>>> contract_dims(Eq(E, m*c**2), contract_quantities=[c])
E == m
>>> decontract_dims(Eq(E, m), contract_quantities=[c], dim_map={E: energy, m: mass})
E == m*c**2
```
