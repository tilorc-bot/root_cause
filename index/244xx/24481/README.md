# 24481: apart() fails to work in simple case

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24481](https://github.com/sympy/sympy/issues/24481) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2023-01-08 |
| **Updated** | 2023-01-12 |

## Body

In the following example, both expressions have three real roots, but `.apart(s)` only recognizes it in the first case.

```
from sympy import *
s = symbols('s')
f1 = (37*s + 300)/((s + 2)*(s**2 + 6*s + 5))
f2 = (37*s + 300)/((s + 2)*(s**2 + 5.9999*s + 5))
print(f1.apart(s))
print(f2.apart(s))
```

Output:

```
115/(12*(s + 5)) - 226/(3*(s + 2))
+ 263/(4*(s + 1))

56.3919214863551*(0.222666679803344*s + 1.0)/(0.166669444490742*s**2 + 1.0*s + 0.833347222453708) 
- 37.6691779451963/(0.5*s + 1.0)
```

