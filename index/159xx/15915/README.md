# 15915: Error substituting a function into an Order

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15915](https://github.com/sympy/sympy/issues/15915) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-02-04 |
| **Updated** | 2021-03-29 |

## Body

Order `O` doesn't like having a function substituted into it:
```julia
In [17]: expr = 1 + x + O(x**2)                                                                                                                

In [18]: expr                                                                                                                                  
Out[18]: 
         ⎛ 2⎞
1 + x + O⎝x ⎠

In [19]: expr.subs(x, y)                                                                                                                       
Out[19]: 
         ⎛ 2⎞
1 + y + O⎝y ⎠

In [20]: expr.subs(x, f(y))                                                                                                                    
---------------------------------------------------------------------------
TypeError 
~/current/sympy/sympy/sympy/series/order.py in _eval_subs(self, old, new)
    441                             e2 = sol.args[1]
    442                             sol = set(e1) - set(e2)
--> 443                         res = [dict(zip((d, ), sol))]
    444                         point = d.subs(res[0]).limit(old, self.point[i])
    445                     newvars[i] = var

TypeError: zip argument #2 must support iteration
```

I would have expected the result to be `1 + f(y) + O(f(x)**2)` but that also comes out strangely:
```julia
In [21]: 1 + f(y) + O(f(x)**2)                                                                                                                 
Out[21]: 
 ⎛ 2   ⎞
O⎝f (x)⎠
```
