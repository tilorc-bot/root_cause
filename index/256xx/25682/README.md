# 25682: Branches for series expansions involving the `abs` function is not handled correctly 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25682](https://github.com/sympy/sympy/issues/25682) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2023-09-14 |
| **Updated** | 2024-03-11 |

## Body

```
>>> x = Symbol('x', negative=True)
>>> 1/abs(sqrt(1 - (-1 + 1/x)**2))
1/Abs(sqrt(1 - (-1 + 1/x)**2))
>>> _.series(x)
-x - x**2 - 3*x**3/2 - 5*x**4/2 - 35*x**5/8 + O(x**6)
>>>
>>> y = Symbol('y', positive=True)
>>> 1/abs(sqrt(1 - (-1 + 1/y)**2))
1/Abs(sqrt(1 - (-1 + 1/y)**2))
>>> _.series(y)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "C:\Users\91989\sympy\sympy\sympy\core\expr.py", line 3034, in series
    s1 = self._eval_nseries(x, n=n, logx=logx, cdir=cdir)
  File "C:\Users\91989\sympy\sympy\sympy\core\power.py", line 1596, in _eval_nseries
    raise NotImplementedError()
NotImplementedError
```

There are two branches for the above series expansion but only one branch is being handled correctly. Results from wolfram 
<img width="254" alt="image" src="https://github.com/sympy/sympy/assets/87052487/b263ea71-a3b0-4181-8538-f2f6693446c3">

