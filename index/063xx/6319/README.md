# 6319: Integrating Borwein integrals hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6319](https://github.com/sympy/sympy/issues/6319) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2012-04-09 |
| **Updated** | 2021-11-19 |

## Body

```
I recently stumbled upon on Borwein Integrals - http://mathworld.wolfram.com/BorweinIntegrals.html and for some fun background see also http://mathoverflow.net/questions/11517/computer-algebra-errors/11607#11607 And I decided to see how it fares in Sympy:

In [1]: timeit(integrate(sin(x)/x * 3*sin(x/3)/x, (x, 0, oo)))
10 loops, best of 3: 142 ms per loop

In [2]: timeit(integrate(sin(x)/x * 3*sin(x/3)/x, (x, 0, oo)))
10 loops, best of 3: 142 ms per loop

In [3]: timeit(integrate(sin(x)/x * 3*sin(x/3)/x * 5*sin(x/5)/x, (x, 0, oo)))
And now my machine seems to keep twiddling its digital thumbs at 100% of CPU for a bit too long...
```

Original issue for #6319: http://code.google.com/p/sympy/issues/detail?id=3220
Original author: https://code.google.com/u/111211129517653688844/

