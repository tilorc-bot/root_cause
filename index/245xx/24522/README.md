# 24522: Not possible to rewrite "complex number" to exp-form

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24522](https://github.com/sympy/sympy/issues/24522) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2023-01-13 |
| **Updated** | 2023-01-16 |

## Body

```
from sympy import *
r = (1 + I*sqrt(3))/2
r.rewrite(exp)
```
comes (sort of) from 
```
x = Symbol('x')
solve(x**3 - 3*x - 1)[0].rewrite(exp)
```

The interesting thing is that one of the terms has a similar expression in the denominator and that disappears, but not the one in the numerator.

(It is possible though to rewrite the expression above to 'cos' and then apply simplify twice to get `-2*sin(pi/18)`, which is what I want.)

I realize that it is not a very general rule to rewrite `Add` to `exp`, but for two terms, one being real and one imaginary, it also seems a bit unfortunate that it is not possible... (Although, I can have missed something here...)

The second solution has a similar problem, while the third solution is rewritten as expected (although that is simply a sum of two cubic roots).
