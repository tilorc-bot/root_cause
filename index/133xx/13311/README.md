# 13311: Does not simplify a*x+a*y+z  to  a*(x+y)+z

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13311](https://github.com/sympy/sympy/issues/13311) |
| **State** | open |
| **Labels** | `polys`, `simplify` |
| **Opened** | 2017-09-14 |
| **Updated** | 2019-02-28 |

## Body

Please consider the following example

```
from sympy import symbols, simplify, count_ops
a,x,y,z=symbols('a x y z')
simplify(a*x+a*y+z)
```

It gives
`  a*x + a*y + z`
instead of 
`  a*(x+y)+z`
even if the number of operations is lower for a*(x+y)+z :

```
count_ops(a*(x + y) + z)
3
```

```
count_ops(a*x + a*y + z)
4
```




