# 25187: maximum failed with NotImplementedError when I try to find a max value of an expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25187](https://github.com/sympy/sympy/issues/25187) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-05-30 |
| **Updated** | 2023-06-16 |

## Body

I tried to find a maximum value of an expression by `maximum` method, but it raised `NotImplementedError`.
Other expressions work normally, but this one failed. I am not sure whether this is a bug.

# Code
Here is the sample code:
```py
from sympy import *

x = symbols("x")
f = csc(x) * (1 - cos(2*pi*cos(x)))

print(maximum(f, x).evalf())
```
Output:
```
Traceback (most recent call last):
  File "C:\Users\user\Desktop\python\notebook\test.py", line 6, in <module>
    print(maximum(f, x).evalf())
  File "c:\users\user\desktop\python\sympy\sympy\calculus\util.py", line 794, in maximum
    return function_range(f, symbol, domain).sup
  File "c:\users\user\desktop\python\sympy\sympy\calculus\util.py", line 199, in function_range
    raise NotImplementedError(
NotImplementedError: Unable to find critical points for (1 - cos(2*pi*cos(x)))*csc(x)
```

By Desmos, this function has the maximum value and is also differentiable.

I though Sympy didnt work maybe because some points are not defined, such as x=0 and x=pi.
So I tried to add an interval to maximum:
```py
from sympy import *

x = symbols("x")
f = csc(x) * (1 - cos(2*pi*cos(x)))

print(maximum(f, x, Interval.open(0, pi)).evalf())
```
or other intervals, it still didnt work.

# Environment
Windows 11 64-bit
Python 3.10
Sympy 1.12
