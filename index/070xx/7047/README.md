# 7047: Python and gmpy ground type specific stuff from "from sympy import *"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7047](https://github.com/sympy/sympy/issues/7047) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `polys` |
| **Opened** | 2013-07-16 |
| **Updated** | 2021-11-19 |

## Body

```
Are Python or gmpy ground type specific things supposed to be imported with "from sympy import *"? 

In [2]: [i for i in dir() if 'python' in i.lower() or 'gmpy' in i.lower()]
Out[2]:
['FF_gmpy',
 'FF_python',
 'GMPYFiniteField',
 'GMPYIntegerRing',
 'GMPYRationalField',
 'PythonFiniteField',
 'PythonIntegerRing',
 'PythonRationalField',
 'QQ_gmpy',
 'QQ_python',
 'ZZ_gmpy',
 'ZZ_python',
 'get_ipython',
 'print_python',
 'python']

The last three are not related to this.
```

Original issue for #7047: http://code.google.com/p/sympy/issues/detail?id=3948
Original author: https://code.google.com/u/asmeurer@gmail.com/

