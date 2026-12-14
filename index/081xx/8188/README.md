# 8188: The C Code printer adds extra suffixes to Dummy symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8188](https://github.com/sympy/sympy/issues/8188) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2014-10-03 |
| **Updated** | 2019-03-24 |

## Body

This is unexpected behavior. I would expect the C printer to print the name of the Dummy symbols as is. Adding an extra suffix prevents you from using d.name to reference the variable in other places in the C code.

@jcrist Do you know why this happens?

```
In [3]: import sympy

In [4]: d = sympy.Dummy()

In [5]: d
Out[5]: _Dummy_16

In [6]: sympy.ccode(d)
Out[6]: 'Dummy_16_17'

In [7]: d.name
Out[7]: 'Dummy_16'
```

