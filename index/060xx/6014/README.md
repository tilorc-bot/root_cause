# 6014: Improve meijerint heuristics

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6014](https://github.com/sympy/sympy/issues/6014) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2011-12-14 |
| **Updated** | 2021-11-19 |

## Body

```
The code to rewrite an "arbitrary" expression in terms of meijer g-functions is very much heuristic; these heuristics certainly warrant improvement. One example that has come up during review is that sometimes for example find_splitting_points can profit from factoring:

In [60]: integrate(cos(x**2 - 2*x + 1), x, meijerg=True)
Out[60]: 
⌠                     
⎮    ⎛ 2          ⎞   
⎮ cos⎝x  - 2⋅x + 1⎠ dx
⌡                     

In [61]: integrate(cos(factor(x**2 - 2*x + 1)), x, meijerg=True)
Out[61]: 
                    ⎛         │         4⎞
                ┌─  ⎜  1/4    │ -(x - 1) ⎟
(x - 1)⋅Γ(1/4)⋅ ├─  ⎜         │ ─────────⎟
               1╵ 2 ⎝1/2, 5/4 │     4    ⎠
──────────────────────────────────────────
                 4⋅Γ(5/4)
```

Original issue for #6014: http://code.google.com/p/sympy/issues/detail?id=2915
Original author: https://code.google.com/u/104531927090589914088/

