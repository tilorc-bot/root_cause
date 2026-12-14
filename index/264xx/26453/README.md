# 26453: `simplify` hangs for complex, trigonometric, surd expression 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26453](https://github.com/sympy/sympy/issues/26453) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-04-03 |
| **Updated** | 2024-11-22 |

## Body

Hi there,

Thanks very much for your work on a brilliant library! I'm using Sympy version `1.12` in Python `3.11.7 `, and trying to understand why calling `simplify()` on the below expression (where `w,x,y` are general, i.e. complex) hangs:

```
expr = sqrt(2)*(-2*w - 1)*sin(x/2 + conjugate(x)/2)/2 + cos(x/2 + conjugate(x)/2)/2)*cos(y/2 + conjugate(y)/2) - (sqrt(2)*(w**2 + 1)*cos(x/2 - conjugate(x)/2)/2 + I*sin(x/2 - conjugate(x)/2)/2)*sin(y/2 + conjugate(y)/2
expr.simplify()
```

To help diagnose, here is the successful evaluation of `simplify()` upon all the constituents of `expr` above. Only the final expression (the difference of `c` and `d` below) invokes a hang:
```python
from sympy import symbols, sqrt, sin, cos, conjugate, I

# complex variables
w, x, y = symbols('w x y')

# Re[x], Re[y]
xAlt = x/2 + conjugate(x)/2
yAlt = y/2 + conjugate(y)/2

# ~ cos(Re[y]) ( cos(Re[y]) - (...) sin(Re[x]) )
a = sqrt(2)*(-2*w - 1)*sin(xAlt)/2 + cos(xAlt)/2

# ~ sin(Re[y]) ( (...) cosh(Im[y]) - sinh(Im[x]) )
b = sqrt(2)*(w**2 + 1)*cos(xAlt)/2 + I*sin(xAlt)/2

c = a * cos(yAlt)
d = b * sin(yAlt)

expr = c - d

# evals fine, immediately
print('a:', a.simplify())
print('b:', b.simplify())
print('c:', c.simplify())
print('d:', d.simplify())

# hangs
print('expr:', expr.simplify())
```

The four preceding simplifys do nothing (which is fine), so output:
```
a: -sqrt(2)*(2*w + 1)*sin(x/2 + conjugate(x)/2)/2 + cos(x/2 + conjugate(x)/2)/2
b: sqrt(2)*(w**2 + 1)*cos(x/2 + conjugate(x)/2)/2 + I*sin(x/2 + conjugate(x)/2)/2
c: -(sqrt(2)*(2*w + 1)*sin(x/2 + conjugate(x)/2) - cos(x/2 + conjugate(x)/2))*cos(y/2 + conjugate(y)/2)/2
d: (sqrt(2)*(w**2 + 1)*cos(x/2 + conjugate(x)/2) + I*sin(x/2 + conjugate(x)/2))*sin(y/2 + conjugate(y)/2)/2
```

Mathematica's [`FullSimplify`](https://reference.wolfram.com/language/ref/FullSimplify.html) does not attempt to simplify this expression further than simply substituting `x/2 + conjugate(x/2)` for `re(x)` (similarly for `y`):
<img width="417" alt="image" src="https://github.com/sympy/sympy/assets/29574749/cf6e7de0-4084-45ae-b50b-5d3acd6cd2cc">

Note that I do __not__ actually need this simplified expression. The _unsimplified_ form of `expr` above is actually fine in my application. I do however need to _attempt_ to simplify this (and an extremely large ensemble of) expression(s), and stop if e.g. it takes more than `100 ms`. Ergo the hanging of the function `simplify()` is the problem, rather than its output.

What's going on behind-the-scenes that's causing sympy to struggle with this expression? Is there a way I can impose a timeout?

