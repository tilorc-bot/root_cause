# 8468: MeijerG (lambdified) Numeric Calculation Incorrect

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8468](https://github.com/sympy/sympy/issues/8468) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2014-11-18 |
| **Updated** | 2019-03-24 |

## Body

Running `isympy` (0.7.5-git with Python 2.7.6-64-bit), I get the following result:

```
In [3]: f1 = lambdify(x, meijerg(((0,0),()),((0,0),()), x), default_array=True)
In [4]: f1(0)
Out[4]: mpf('0.0')
```

However, `meijerg(((0,0),()),((0,0),()), x)` is supposed to be equal to `log(x)/(x-1)`, so the result should be `oo`.  The correct result checks out with Mathematica, as well.

