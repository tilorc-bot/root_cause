# 18988: Unit prefixes are not associative in multiplication

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18988](https://github.com/sympy/sympy/issues/18988) |
| **State** | open |
| **Labels** | `physics.units`, `printing.pretty` |
| **Opened** | 2020-03-28 |
| **Updated** | 2020-09-28 |

## Body

Multiplication involving units and prefixes like kilo is not associative. I think most users would be surprised by this:
```julia
In [1]: from sympy.physics.units import kilo, meter                                                                               

In [2]: (2*kilo)*meter                                                                                                            
Out[2]: 2⋅Prefix('kilo', 'k', 3)⋅meter

In [3]: 2*(kilo*meter)                                                                                                            
Out[3]: 2000⋅meter
```
Without the brackets this defaults to the former
```julia
In [4]: 2*kilo*meter                                                                                                              
Out[4]: 2⋅Prefix('kilo', 'k', 3)⋅meter
```
I guess that keeping kilo as a prefix rather than converting it to 1000 is probably desired in which case maybe the problem is in the `__mul__` methods for kilo/meter.

Also the pretty printing for kilo should be improved.

This arose while working on #18844 where for the time-being I have modified a few tests related to this that use `linsolve` with units and prefixes.
