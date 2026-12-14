# 11059: The shape of output is wrong when integrating a zero matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11059](https://github.com/sympy/sympy/issues/11059) |
| **State** | open |
| **Labels** | `integrals`, `matrices` |
| **Opened** | 2016-04-28 |
| **Updated** | 2019-03-17 |

## Body

Code causes this error:

```
from sympy import Matrix, integrate, symbols

ma = Matrix([1, 0])
t, to = symbols('t, to')
inte = integrate(ma, (to, 0, t))
print('inte=', inte)  # inte = Matrix([t, 0]), as expected

ma = Matrix([0, 0])
t, to = symbols('t, to')
inte = integrate(ma, (to, 0, t))  
print('inte=', inte)  # inte = 0, expecting Matrix([0, 0])
```

I'm using master branch of sympy under windows 10 and Python 3.5

