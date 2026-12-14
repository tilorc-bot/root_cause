# 19064: is it possible to simplify an expression without solving the equation?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19064](https://github.com/sympy/sympy/issues/19064) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-04-03 |
| **Updated** | 2020-04-03 |

## Body

# situation
For example, in [Extreme Algebra Question](https://www.youtube.com/watch?v=1TBVeuOcY1w), if we have known
```
a + b + c = 1
a**2 + b**2 + c**2 = 2
a**3 + b**3 + c**3 = 3
```
so 
```
a**5 + b**5 + c**5 = 6
```

Of cause, we can solve this by
```python
from sympy import *
a, b, c = symbols('a b c')
ans = nonlinsolve([ a+b+c-1, a**2+b**2+c**2-2, a**3+b**3+c**3-3 ], [a, b, c])
for i in ans: 
    print(simplify(i[0]**5 + i[1]**5  + i[2]**5))
```
which prints
```
6
6
6
6
6
6
```
so we know the answer is 6 no matter which solution `[a, b, c]` is used.

there are some other examples, for example, in [Not Extreme Algebra](https://www.youtube.com/watch?v=f8VuJmjw0fU). If we have
```
a*x + b*y = 3
a*x**2 + b*y**2 = 7
a*x**3 + b*y**3 = 16
a*x**4 + b*y**4 = 42
```
then
```
a*x**5 + b*y**5 = 20
```

# question
can we get the answer if we do not solve the non-linear equation really in sympy? If not, sorry, is there any other package can be used?

thanks

