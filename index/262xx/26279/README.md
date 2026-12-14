# 26279: Can't print vector.outer() products

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26279](https://github.com/sympy/sympy/issues/26279) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-02-26 |
| **Updated** | 2025-08-25 |

## Body

Printing anything involving vector.outer() products fails. 
```
from sympy.vector import CoordSys3D
N = CoordSys3D('N')
Av = 1*N.i
Av.outer(Av)
```
Results in output as raw text, highlighted yellow in red font: 
```\displaystyle \left(\mathbf{\hat{i}_{N}}{\middle|}\mathbf{\hat{i}_{N}}\right)```

All other printed output succeeds. Tested in latest JupyterLab and Sympy Live
