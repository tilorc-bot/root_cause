# 21649: stats.std for error propegation does not return

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21649](https://github.com/sympy/sympy/issues/21649) |
| **State** | open |
| **Labels** | `Performance`, `integrals`, `integrals.heurisch` |
| **Opened** | 2021-06-22 |
| **Updated** | 2021-06-22 |

## Body

The following code to implement error propegation does not work. Sympy hangs on the calculation of the standard deviation without returning error. Seems to be looping internally as can be seen with pdb. 

Is this a known issue? Any help would be appreciated.

```import sympy as sp
import sympy.stats
import scipy

v0 = 200
x0 = 100
y0 = 50
g = 9.81

V = sp.stats.Normal('v', v0, 1)
T = sp.stats.Normal('t', sp.pi/4, sp.pi/180)
xmax = V**2*sp.sin(T)*sp.cos(T)/g + x0
Sx = sp.stats.std(xmax)
print(Sx)
