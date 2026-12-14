# 21538: Singularity handling for plot 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21538](https://github.com/sympy/sympy/issues/21538) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2021-05-28 |
| **Updated** | 2021-06-01 |

## Body

Just run very simple code:
import sympy as sp
x = sp.Symbol('x')
sp.plot((sp.sin(x))/sp.cos(x),ylim=[-50,50])

![image](https://user-images.githubusercontent.com/21272155/119986555-905ff580-bff6-11eb-84bd-7265bf17214e.png)
this singularity issue on plot  happened
