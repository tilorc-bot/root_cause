# 19955: apart_list() does not seem to support " full=True " mode

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19955](https://github.com/sympy/sympy/issues/19955) |
| **State** | open |
| **Labels** | `polys`, `simplify` |
| **Opened** | 2020-08-12 |
| **Updated** | 2020-08-12 |

## Body

... whereas apart() does.

the following example works :
```
import sympy as sp
sp.var('s t')

Hstab = 1/(s**3+s**2+5*s+4)
Hstab = sp.apart(Hstab,full=True).doit().evalf()
display(Hstab)
```

whereas the following drops an error : 
```
import sympy as sp
sp.var('s t')

Hstab = 1/(s**3+s**2+5*s+4)
Hstab_list = sp.apart_list(Hstab,full=True)
```


As discussed with Aaron Meurer,  we would expect apart() to just be assemble_partfrac_list(apart_list()), but apparently there is a lot of duplicated logic. 

Best regards,
   Mike
