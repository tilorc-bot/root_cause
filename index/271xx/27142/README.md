# 27142: `Integral.replace` with a wildcard gives wrong result and introduces new previously non-existant symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27142](https://github.com/sympy/sympy/issues/27142) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2024-10-07 |
| **Updated** | 2024-10-27 |

## Body

example:

```
from sympy import Wild, Integral, Symbol
q,p,s,t = map(Wild,'qpst')
a,b,c,d = map(Symbol,'abcd')
Integral(a+b,(b,c,d)).replace(Integral(q,(p,s,t)),q)
```

![Image](https://github.com/user-attachments/assets/3d4520ca-d8ca-4164-bbde-18bb4426cf8b)

I expected the result to be simply `a+b` while instead the result involves the newly created symbol `Symbol('_0')`
