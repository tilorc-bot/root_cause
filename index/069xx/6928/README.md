# 6928: Should Integral.subs (and Subs(Integral)) on an indefinite integral return an integral with two limits

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6928](https://github.com/sympy/sympy/issues/6928) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2013-05-17 |
| **Updated** | 2015-04-17 |

## Body

```
This is related to issue 5670 (and I hope I don't contradict myself from there too much).  Right now, we have

In [137]: Integral(f(x), x).subs(x, 2)
Out[137]:
⌠
⎮ f(2) dx
⌡

Would it be more correct to instead return this

In [138]: Integral(f(x), (x, 2))
Out[138]:
2
⌠
⎮ f(x) dx
⌡


That literally means, the integral of f(x) evaluated at x = 2.
```

Original issue for #6928: http://code.google.com/p/sympy/issues/detail?id=3829
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #5670

