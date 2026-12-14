# 14212: Sums of powers of a*x + b

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14212](https://github.com/sympy/sympy/issues/14212) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2018-02-14 |
| **Updated** | 2019-02-26 |

## Body

```
>>> Sum((3*x + 2)**k, (k,0,n)).doit()
⎧       n + 1          for 3⋅x + 2 = 1
⎪                                     
⎪           n + 1                     
⎨- (3⋅x + 2)      + 1                 
⎪────────────────────     otherwise   
⎪      -3⋅x - 1                       
⎩                                     
```
I think it would be better if the top condition was `for x = -1/3`
Perhaps this also applies to #14132 

```
>>> diff(Sum((x - a)**k, (k,0,5)).doit(), x)
                       4             3             2    
-2⋅a + 2⋅x + 5⋅(-a + x)  + 4⋅(-a + x)  + 3⋅(-a + x)  + 1
```
I think it would be better if `2*(x - a)` was not expanded and if the whole was written in ascending or descending powers of `x - a`

```
>>> n  = symbols('n', positive=True, integer=True)
>>> integrate(Sum((3*x + 2)**k, (k,0,n)).doit(), (x, 0, 1))
   n           ⎛   2⋅ⅈ⋅π          ⎞               n         ⎛   2⋅ⅈ⋅π         
4⋅2 ⋅n⋅lerchphi⎝2⋅ℯ     , 1, n + 2⎠⋅Γ(n + 2)   8⋅2 ⋅lerchphi⎝2⋅ℯ     , 1, n + 
──────────────────────────────────────────── + ───────────────────────────────
                 3⋅Γ(n + 3)                                    3⋅Γ(n + 3)     

 ⎞                n           ⎛   2⋅ⅈ⋅π          ⎞                n         ⎛ 
2⎠⋅Γ(n + 2)   25⋅5 ⋅n⋅lerchphi⎝5⋅ℯ     , 1, n + 2⎠⋅Γ(n + 2)   50⋅5 ⋅lerchphi⎝5
─────────── - ───────────────────────────────────────────── - ────────────────
                                3⋅Γ(n + 3)                                    

  2⋅ⅈ⋅π          ⎞                  
⋅ℯ     , 1, n + 2⎠⋅Γ(n + 2)   log(4)
─────────────────────────── - ──────
 3⋅Γ(n + 3)                     3                           
```


