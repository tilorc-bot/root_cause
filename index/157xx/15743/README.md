# 15743: evalf hangs with expression involving CRootOf

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15743](https://github.com/sympy/sympy/issues/15743) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2019-01-05 |
| **Updated** | 2021-12-03 |

## Body

The following expression arises from `test_nth_linear_constant_coeff_homogeneous_rootof_sol` and seems to cause `evalf()` to hang (I haven't waited more than an hour):

```python
sol = -2*exp(CRootOf(x**5 + 11*x - 2, 0)) + exp(CRootOf(x**5 + 11*x - 2, 0))*CRootOf(x**5 + 11*x - 2, 0)**5 + 11*exp(CRootOf(x**5 + 11*x - 2, 0))*CRootOf(x**5 + 11*x - 2, 0) + 11*exp(CRootOf(x**5 + 11*x - 2, 3))*CRootOf(x**5 + 11*x - 2, 3) + exp(CRootOf(x**5 + 11*x - 2, 4))*CRootOf(x**5 + 11*x - 2, 4)**5 - 2*exp(CRootOf(x**5 + 11*x - 2, 4)) + exp(CRootOf(x**5 + 11*x - 2, 1))*CRootOf(x**5 + 11*x - 2, 1)**5 + 11*exp(CRootOf(x**5 + 11*x - 2, 2))*CRootOf(x**5 + 11*x - 2, 2) - 2*exp(CRootOf(x**5 + 11*x - 2, 2)) - 2*exp(CRootOf(x**5 + 11*x - 2, 1)) + 11*exp(CRootOf(x**5 + 11*x - 2, 1))*CRootOf(x**5 + 11*x - 2, 1) + exp(CRootOf(x**5 + 11*x - 2, 2))*CRootOf(x**5 + 11*x - 2, 2)**5 - 2*exp(CRootOf(x**5 + 11*x - 2, 3)) + exp(CRootOf(x**5 + 11*x - 2, 3))*CRootOf(x**5 + 11*x - 2, 3)**5 + 11*exp(CRootOf(x**5 + 11*x - 2, 4))*CRootOf(x**5 + 11*x - 2, 4)

sol.evalf()
```

The expression pretty-printed is:
```julia
In [17]: pprint(sol)                                                                                                                                          
            ⎛ 5              ⎞           ⎛ 5              ⎞                          5              ⎛ 5              ⎞                                      
     CRootOf⎝x  + 11⋅x - 2, 0⎠    CRootOf⎝x  + 11⋅x - 2, 0⎠        ⎛ 5              ⎞        CRootOf⎝x  + 11⋅x - 2, 0⎠        ⎛ 5              ⎞       CRoot
- 2⋅ℯ                          + ℯ                         ⋅CRootOf⎝x  + 11⋅x - 2, 0⎠  + 11⋅ℯ                         ⋅CRootOf⎝x  + 11⋅x - 2, 0⎠ + 11⋅ℯ     

  ⎛ 5              ⎞                                     ⎛ 5              ⎞                          5             ⎛ 5              ⎞           ⎛ 5         
Of⎝x  + 11⋅x - 2, 3⎠        ⎛ 5              ⎞    CRootOf⎝x  + 11⋅x - 2, 4⎠        ⎛ 5              ⎞       CRootOf⎝x  + 11⋅x - 2, 4⎠    CRootOf⎝x  + 11⋅x -
                    ⋅CRootOf⎝x  + 11⋅x - 2, 3⎠ + ℯ                         ⋅CRootOf⎝x  + 11⋅x - 2, 4⎠  - 2⋅ℯ                          + ℯ                   

     ⎞                          5              ⎛ 5              ⎞                                       ⎛ 5              ⎞             ⎛ 5              ⎞   
 2, 1⎠        ⎛ 5              ⎞        CRootOf⎝x  + 11⋅x - 2, 2⎠        ⎛ 5              ⎞      CRootOf⎝x  + 11⋅x - 2, 2⎠      CRootOf⎝x  + 11⋅x - 2, 1⎠   
      ⋅CRootOf⎝x  + 11⋅x - 2, 1⎠  + 11⋅ℯ                         ⋅CRootOf⎝x  + 11⋅x - 2, 2⎠ - 2⋅ℯ                          - 2⋅ℯ                          + 

           ⎛ 5              ⎞                                     ⎛ 5              ⎞                          5             ⎛ 5              ⎞           ⎛ 5
    CRootOf⎝x  + 11⋅x - 2, 1⎠        ⎛ 5              ⎞    CRootOf⎝x  + 11⋅x - 2, 2⎠        ⎛ 5              ⎞       CRootOf⎝x  + 11⋅x - 2, 3⎠    CRootOf⎝x 
11⋅ℯ                         ⋅CRootOf⎝x  + 11⋅x - 2, 1⎠ + ℯ                         ⋅CRootOf⎝x  + 11⋅x - 2, 2⎠  - 2⋅ℯ                          + ℯ          

              ⎞                          5              ⎛ 5              ⎞                          
 + 11⋅x - 2, 3⎠        ⎛ 5              ⎞        CRootOf⎝x  + 11⋅x - 2, 4⎠        ⎛ 5              ⎞
               ⋅CRootOf⎝x  + 11⋅x - 2, 3⎠  + 11⋅ℯ                         ⋅CRootOf⎝x  + 11⋅x - 2, 4⎠
```

I have tried to simplify this expression for this issue but if I remove any single term then the problem no  longer occurs (`evalf` returns immediately).
