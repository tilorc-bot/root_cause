# 23760: Incorrect rewrites between trig functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23760](https://github.com/sympy/sympy/issues/23760) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2022-07-11 |
| **Updated** | 2022-11-14 |

## Body

Here is an extended test of trig rewrites for special values. Essentially this tests that e.g. `sin(x).subs(x, I) == sin(x).rewrite(tan).subs(x, I)` but for many combinations of different trig, hyperbolic and inverse functions and many special values. The corresponding test for non-special real or complex values passes fine apart from a few places where floating point evaluation can be improved (https://github.com/sympy/sympy/pull/22993#issuecomment-1159719836). For special values though there are many failures:
```python
from sympy import *

x = symbols('x')

funcs = [cos, sin, tan, cot , csc , sec , acos, asin, atan, acot , acsc , asec,
         cosh, sinh, tanh, coth, csch, sech, acosh, asinh, atanh, acoth, acsch, asech]

points = [
    0, 1, -1, I, -I, 1+I, 1-I, -1+I, -1-I, oo, -oo, I*oo, -I*oo, zoo, pi, pi/2
]

bad = 0
total = 0
for f1 in funcs:
    for f2 in funcs:
        total += 1
        expr1 = f1(x)
        expr2 = expr1.rewrite(f2)
        fine = True
        for p in points:
            if expr1.subs(x, p).n() != expr2.subs(x, p).n():
                print()
                print(f1, f2, p)
                print(expr1, ' --> ', expr2)
                print(expr1.subs(x, p), expr2.subs(x, p))
                print(expr1.subs(x, p).n(5), expr2.subs(x, p).n(5))
                fine = False
        if not fine:
            bad += 1

print(bad, 'bad rewrites out of', total)
```
If you run the script above you will see a lot of output like:
```
cos csc oo*I
cos(x)  -->  1/csc(-x + pi/2)
oo nan
oo nan

cos csc -oo*I
cos(x)  -->  1/csc(-x + pi/2)
oo nan
oo nan

cos sec oo
cos(x)  -->  1/sec(x)
AccumBounds(-1, 1) AccumBounds(-oo, oo)
AccumBounds(-1, 1) AccumBounds(-oo, oo)
```
And then finally:
```python
83 bad rewrites out of 576
```
Implying that there are a lot of `_eval_rewrite` or `eval` methods that could be improved.

Some cases are really fine like this one where we have different expressions but really they represent the same number (perhaps the test script could be improved e.g. by using `chop`):
```python
asin asec -I
asin(x)  -->  -asec(1/x) + pi/2
-I*log(1 + sqrt(2)) pi/2 - asec(I)
-0.88137*I 0.e-10 - 0.88137*I
```

In some cases the problem is returning `oo` rather than `zoo` or vice-versa. Others are AccumBounds with different boundaries (which are less important). Some are `oo` vs `nan`.

The most important bugs are the ones where a sensible value turns into a not sensible one like:
```
tan sec -oo*I
tan(x)  -->  sec(x)/sec(x - pi/2)
-I nan
-1.0*I nan
```
That rewrite should probably use a Piecewise.

Here a sensible value turns into an AccumBounds:
```
acot atan 0
acot(x)  -->  atan(1/x)
pi/2 AccumBounds(-pi/2, pi/2)
1.5708 AccumBounds(-pi/2, pi/2)
```
Even worse is if a sensible value turns into an incorrect but otherwise sensible looking value:
```
atan acot -oo
atan(x)  -->  acot(1/x)
-pi/2 pi/2
-1.5708 1.5708
```

Edit: add pi and pi/2 as well.
