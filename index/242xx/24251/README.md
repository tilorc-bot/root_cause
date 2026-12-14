# 24251: series reversion does wrong calculations for multvariate functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24251](https://github.com/sympy/sympy/issues/24251) |
| **State** | open |
| **Labels** | `ringseries` |
| **Opened** | 2022-11-12 |
| **Updated** | 2022-11-13 |

## Body

The method cannot invert a linear function with symbolic coefficient.

```
from sympy.polys.ring_series import rs_series_reversion
from sympy.abc import x,y,k

f = x*k

R = f.as_poly(x).domain
Rx = R[x,y]
xr = Rx.from_sympy(x)
kr = Rx.from_sympy(k)
fr = Rx.from_sympy(f)

assert(fr==xr*kr) # poly in [x,y] over Z[x]
assert rs_series_reversion(fr,xr,2,y) == 0
```

Seems caused by this illegitimate division operation (it works only when the inversion works within the ring supplied).

https://github.com/sympy/sympy/blob/45572b52a401d73fa17001a28ee28276d6e76b1c/sympy/polys/ring_series.py#L640

If we set the debugger after this line, we get:

```
In [4]: from sympy.polys.ring_series import rs_series_reversion
   ...: from sympy.abc import x,y
   ...: 
   ...: f = x*y
   ...: 
   ...: R = f.as_poly(x).domain
   ...: Rx = R[x]
   ...: xr = Rx.from_sympy(x)
   ...: yr = Rx.from_sympy(y)
   ...: fr = Rx.from_sympy(f)
   ...: 
   ...: assert(fr==xr*yr) # poly in [y] over Z[x]
   ...: assert rs_series_reversion(fr,xr,2,xr) == 0
> /home/azureuser/projects/sympy/sympy/polys/ring_series.py(679)rs_series_reversion()
-> for i in range(2, n):
(Pdb) r
--Return--
> /home/azureuser/projects/sympy/sympy/polys/ring_series.py(683)rs_series_reversion()->0
-> return r
(Pdb) quit
```


