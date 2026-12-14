# 11506: cancel on expressions with exponentials

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11506](https://github.com/sympy/sympy/issues/11506) |
| **State** | open |
| **Labels** | `polys`, `simplify` |
| **Opened** | 2016-08-11 |
| **Updated** | 2017-06-22 |

## Body

Consider this example:

``` py
In [6]: cancel((exp(x) + 1)/exp(x))
Out[6]:
⎛ x    ⎞  -x
⎝ℯ  + 1⎠⋅ℯ

In [7]: cancel(log((exp(x) + 1)/exp(x)))
Out[7]:
   ⎛     -x⎞
log⎝1 + ℯ  ⎠
```

I believe what is happening here is that in the first case, it views it as a rational function in `exp(x)`, and hence it isn't cancelled (`(x + 1)/x` is already in lowest terms). In the second case, it views the argument of the log as a rational function in `exp(-x)`, so it cancels it (as `(1/x + 1)*x` -> `1 + x`).

It ought to be more consistent here. 

Another issue is that you can't tell it what generator to use:

``` py
In [8]: cancel((exp(x) + 1)/exp(x), exp(-x))
Out[8]:
⎛ x    ⎞  -x
⎝ℯ  + 1⎠⋅ℯ

In [9]: cancel((exp(x) + 1)/exp(x), exp(x))
Out[9]:
⎛ x    ⎞  -x
⎝ℯ  + 1⎠⋅ℯ
```

This came up at https://stackoverflow.com/questions/38880320/how-does-sympy-simplify-lnexpx1-expx-to-log1exp-x

