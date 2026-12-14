# 22590: Regarding Dirichlet's test of convergence in summations.py

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22590](https://github.com/sympy/sympy/issues/22590) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2021-12-03 |
| **Updated** | 2022-03-30 |

## Body

 I wanted to know about implementation of dirichlet's test for convergence . There is a patch for this but I don't think that is helping anywhere .Is the implementation complete ?? Atleast there is no specific test which requires this patch currently in `test_sums_products.py` , so even this needs to be looked into (adding specific tests case that suffice each convergence test).                                                                                                                                                    I came across this while I was debugging one of my other Pr's in concrete . The whole point of asking this is that I realized that we use `order` in some of our tests like the p-series test   
```
        order = O(sequence_term, (sym, S.Infinity))

        ### --------- p-series test (1/n**p) ---------- ###
        p_series_test = order.expr.match(sym**p)
        if p_series_test is not None:
            if p_series_test[p] < -1:
                return S.true
            if p_series_test[p] >= -1:
                return S.false  
```
Now because of this (tests involving order) ....... cases which would specifically be answered by dirichlet's (all should give True) are giving false . These should be giving `NotImplementedError` rather than `False`, cause I don't see the current dirichlet's  code giving out the correct answer !!For example        
                                                                                                                                                                                                                                                                                                                                                                                           
  ```
>>> Sum(sin(n)/n, (n, 1, oo)).is_convergent()
False
>>> Sum((cos(n) - cos((n+1)))/n , (n, 1, oo)).is_convergent()
False
>>> Sum((cos(n))/ln(n + 10) , (n, 1, oo)).is_convergent()
False
>>> Sum((n*sin(n))/(1 + n**2), (n, 1, oo)).is_convergent()
False
```                                                                                                                                                                                                                 
All results should be giving `True`. The first one is also of of the XFail tests and used to give the Not implemented error  in earlier version of sympy . I don't think current Direchlet's code could answer these and would expect `NotImplementedError ` for the same but the problem is tests involving `order` are dealing with these wrongly giving wrong answers . This is because `O(sin(n)/n , (n, oo))` is `O(1/n , (n, oo))` hence by p-series and other tests involving order would give us `False` in return even if Dirichlet's test was implemented correctly to solve these       
Maybe @oscargus could guide me for this !
