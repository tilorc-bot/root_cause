# 17610: Functions in Sphinx do not show "function"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17610](https://github.com/sympy/sympy/issues/17610) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2019-09-11 |
| **Updated** | 2019-12-31 |

## Body

See for instance https://docs.sympy.org/dev/modules/functions/special.html#sympy.functions.special.gamma_functions.digamma (c.f. https://github.com/sympy/sympy/issues/17596). 

The classes are listed like

```
class sympy.functions.special.gamma_functions.polygamma
```

but the functions are like

```
sympy.functions.special.gamma_functions.digamma(x)
```

The functions should be like the classes: 

```
function sympy.functions.special.gamma_functions.digamma(x)
```

I don't know how easy this is to fix. 

CC @sympy/gsod 
