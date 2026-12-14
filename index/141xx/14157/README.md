# 14157: Unnecessary complications with Sum((4*k + 1)*factorial(k)/factorial(2*k + 1), (k, 0, n))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14157](https://github.com/sympy/sympy/issues/14157) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2018-02-11 |
| **Updated** | 2019-02-26 |

## Body

```
>>> pprint(Sum((4*k + 1)*factorial(k)/factorial(2*k + 1), (k, 0, n)).doit())
                                                               ⎛ 2⋅n + 3      
                                                               ⎜2       ⋅(-n -
   2⋅n + 3            1/4                            4⋅(n + 1)⋅⎜──────────────
  2       ⋅(n + 3/2)⋅ℯ   ⋅(n + 1)!⋅γ(n + 3/2, 1/4)             ⎝              
- ──────────────────────────────────────────────── - ─────────────────────────
                     (2⋅n + 3)!                                               

       1/4                          ⎞              ⎛                     -1/4⎞
 3/2)⋅ℯ   ⋅γ(n + 3/2, 1/4)   2⋅n + 3⎟              ⎜  3⋅√π⋅erf(1/2)   3⋅ℯ    ⎟
────────────────────────── + ───────⎟⋅(n + 1)!   2⋅⎜- ───────────── + ───────⎟
  4⋅n + 4                    2⋅n + 2⎠              ⎝        2            2   ⎠
────────────────────────────────────────────── + ─────────────────────────────
      (2⋅n + 3)!                                                 3            

                            
  1/4                       
⋅ℯ                          
                1/4         
───── + 1 + √π⋅ℯ   ⋅erf(1/2)
>>> pprint(simplify(Sum((4*k + 1)*factorial(k)/factorial(2*k + 1), (k, 0, n)).doit()))
 -2⋅n - 1 ⎛ 2⋅n + 1               2⋅n + 2                  ⎞
2        ⋅⎝2       ⋅(n - 1/2)! + 2       ⋅n⋅(n - 1/2)! - √π⎠
────────────────────────────────────────────────────────────
                         (n + 1/2)!            
```
Gospers algorithm (which is available) gives 
```
      n!        
- ────────── + 2
  (2⋅n + 1)!    
```

I think it is pretty rare to use factorial notation when the argument is not a non-negative integer

Would this also be considered to be a bug in `simplify`, or is that expecting too much from `simplify`
                            


