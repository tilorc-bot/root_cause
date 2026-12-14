# 6460: Multiline inputs do not set variables correctly in SymPy Live

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6460](https://github.com/sympy/sympy/issues/6460) |
| **State** | open |
| **Labels** | `Bug`, `SymPy Live`, `imported` |
| **Opened** | 2012-08-16 |
| **Updated** | 2021-11-19 |

## Body

```
This is perhaps related to issue 6456 .

>>> eq = dsolve(x*f(x).diff(x) - f(x) - x*sin(f(x)/x), f(x),
... hint='1st_homogeneous_coeff_subs_indep_div_dep_Integral',
... simplify=False)
>>> pprint(eq)
Traceback (most recent call last):
  File "<string>", line 1, in <module>
NameError: name 'eq' is not defined
```

Original issue for #6460: http://code.google.com/p/sympy/issues/detail?id=3361
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #6456

