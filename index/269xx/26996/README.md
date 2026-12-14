# 26996: sym.S.ImaginaryUnit == 1j  gives False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26996](https://github.com/sympy/sympy/issues/26996) |
| **State** | open |
| **Labels** | `core`, `floats` |
| **Opened** | 2024-08-25 |
| **Updated** | 2024-09-16 |

## Body

Based on 

> Zero is a singleton, and can be accessed by ``S.Zero``

And 

```
In [1]: sym.S.Zero == 0                                                                       
Out[1]: True              
```

Why this gives false

```
In [219]: sym.I == 1.0j                                                                         
Out[219]: False                                                                                 

In [220]: sym.S.ImaginaryUnit == 1j                                                             
Out[220]: False                            
```
