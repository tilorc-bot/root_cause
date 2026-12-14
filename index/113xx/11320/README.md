# 11320: Example where HolonomicFunction works but MeijerG fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11320](https://github.com/sympy/sympy/issues/11320) |
| **State** | open |
| **Labels** | `holonomic` |
| **Opened** | 2016-06-29 |
| **Updated** | 2016-07-21 |

## Body

```
In [36]: meijerint_indefinite((cos(x)/x)**2, x)

In [40]: from_sympy((cos(x)/x)**2).integrate(x).to_sympy()
Out[40]: 

                                                                       3⋅√2⋅(-
 2    2        ⎛   2                  2   ⎞ ⎛   2                  ⎞          
x ⋅cos (1) - 3⋅⎝- x  + x⋅Si(2⋅x) - sin (x)⎠⋅⎝cos (1) + 1 + 2⋅sin(2)⎠ + ───────

──────────────────────────────────────────────────────────────────────────────


                                                                 ⎛π    ⎞      
2⋅x⋅log(x) + 2⋅x⋅Ci(2⋅x) - x⋅log(4) - 2⋅γ⋅x + 2⋅x - sin(2⋅x))⋅sin⎜─ + 1⎟⋅cos(1
                                                                 ⎝4    ⎠      
──────────────────────────────────────────────────────────────────────────────
                                   2                                          
──────────────────────────────────────────────────────────────────────────────
x                                                                             


)

─

─


```

We should check that the answer is actually correct.

