# 21340: `trigsimp` of `(tan(x)**2 - sec(x)**2 + 1) / (sin(x)**2 + cos(x)**2 - 1)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21340](https://github.com/sympy/sympy/issues/21340) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2021-04-17 |
| **Updated** | 2021-04-19 |

## Body

This is one of the problem mentioned in *Lamagna, Computer Algebra: Concepts and Techniques, Ch.9* that can test out the fallacy of automated cancelling `f(x)/f(x)`. I think that the result of `fu` is incorrect.

```python3
In [1]: x = Symbol('x')

In [2]: expr = (tan(x)**2 - sec(x)**2 + 1) / (sin(x)**2 + cos(x)**2 - 1)

In [3]: simplify(expr)
Out[3]: nan

In [4]: trigsimp(expr)
Out[4]: nan

In [5]: trigsimp(expr, method='fu')
Out[5]:
   1
───────
   2
cos (x)
```
