# 19731: radsimp does not correctly rationalize cubic roots

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19731](https://github.com/sympy/sympy/issues/19731) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-07-09 |
| **Updated** | 2020-07-12 |

## Body

```
>>> from sympy import *
>>> radsimp(1/(sqrt(2) + cbrt(3)))
(-3**(1/3) + sqrt(2))/(2 - 3**(2/3))
```
The documentation says that it rationalizes the denominator, it's not really 'rationalizing' because there is still a cubic root in the denominator.

I think that `rad_rationalize` does not also work with cubic roots and it hangs. Although I have not read the code carefully yet, I'd suspect that a careless use of the formula `a**2 - b**2` for cubic roots could have caused the infinite loop.

Although I think that there are more elegant formulas for rationalizing n'th roots or a linear combination of powers of n'th roots 
https://www.jstor.org/stable/10.4169/math.mag.88.2.121?seq=1
I still don't believe that those formulas are foolhardy for symbolic computation (what happens if sympy is not able to figure out `cbrt(2*sqrt(6) + 5)` is a power of `cbrt(sqrt(2) + sqrt(3))` or such)

And I've though about the fallback strategy like below which gives stupidly large amount of multiplications, but can be guaranteed to succeed rationalizing everything.

1. Lift every terms into same n'th roots
  ![image](https://user-images.githubusercontent.com/34944973/87072818-645d4980-c257-11ea-9d60-520b56a00f63.png)
  ![image](https://user-images.githubusercontent.com/34944973/87072799-5b6c7800-c257-11ea-9d31-a61c6a9ac602.png)

2. Rationalize by multiplying the numerator and denominator
  ![image](https://user-images.githubusercontent.com/34944973/87072410-a76aed00-c256-11ea-881b-29f355c90bfe.png)

3. For nested radicals, if the topmost process is applied, it can strip off one level and the same procedure
  ![image](https://user-images.githubusercontent.com/34944973/87072921-88208f80-c257-11ea-9888-def0462e3290.png)

And although I can't give any proof about this (It may be mathematically wrong or not)
At least I have tested this with SymPy that this formula works in scalable way, regardless of some radical terms are power of other terms or `n` is prime, composite or not.
```
from sympy import *

n = 4
w = exp(-I*2*pi/n)

a1, a2, a3 = symbols('a_1, a_2, a_3', rational=True)
b1, b2, b3 = symbols('b_1, b_2, b_3', integer=True)
expr = root(a1, n) + root(a2, n)*w**b2 + root(a3, n)*w**b3
expr = Product(expr, (b2, 0, n-1))
expr = Product(expr, (b3, 0, n-1))

display(expr)
display(expr.rewrite(cos).doit().expand())
```
