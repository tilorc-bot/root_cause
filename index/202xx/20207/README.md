# 20207: Pretty printing issue for `Symbol('x_input')`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20207](https://github.com/sympy/sympy/issues/20207) |
| **State** | open |
| **Labels** | `printing.pretty` |
| **Opened** | 2020-10-05 |
| **Updated** | 2020-10-13 |

## Body

In isympy I see something like:
```julia
In [27]: Symbol('x_input')                                                                                                                     
Out[27]: xᵢₙₚᵤₜ

In [28]: s = pretty(_)                                                                                                                         

In [29]: [hex(ord(c)) for c in s]                                                                                                              
Out[29]: ['0x78', '0x1d62', '0x2099', '0x209a', '0x1d64', '0x209c']
```
It looks like these are valid unicode characters for subscript letters but they don't display properly in the terminal or browser. Maybe we shouldn't use those particular codes...
