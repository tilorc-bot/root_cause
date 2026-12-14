# 20957: Bizarre failure in as_expr_set_pairs for a univariate Piecewise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20957](https://github.com/sympy/sympy/issues/20957) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise` |
| **Opened** | 2021-02-13 |
| **Updated** | 2021-02-17 |

## Body

The following piecewise function fails with the message "Sorry, as_set has not yet been implemented for multivariate expressions" even though the function is not multivariate:

```
In [9]: pw = piecewise_fold(Abs(diff(Min(x,S.Half))).rewrite(Piecewise)) 
   ...: pprint(pw) 
   ...: pw.as_expr_set_pairs(Interval(0, 1))                                                                                   
⎧  0    for (θ(0) ≥ 0 ∨ x > 1/2 ∨ x ≠ 1/2) ∧ x - 1/2 > 0
⎪                                                       
⎪θ(0)   for x - 1/2 = 0 ∧ (θ(0) ≥ 0 ∨ x > 1/2 ∨ x ≠ 1/2)
⎪                                                       
⎪  1    for (θ(0) ≥ 0 ∨ x > 1/2 ∨ x ≠ 1/2) ∧ x - 1/2 < 0
⎨                                                       
⎪  0                    for x - 1/2 > 0                 
⎪                                                       
⎪-θ(0)                  for x - 1/2 = 0                 
⎪                                                       
⎩ -1                    for x - 1/2 < 0                 
---------------------------------------------------------------------------
NotImplementedError                       Traceback (most recent call last)
<ipython-input-9-e13e92efa07b> in <module>
      1 pw = piecewise_fold(Abs(diff(Min(x,S.Half))).rewrite(Piecewise))
      2 pprint(pw)
----> 3 pw.as_expr_set_pairs(Interval(0, 1))

~/sympy/sympy/functions/elementary/piecewise.py in as_expr_set_pairs(self, domain)
    906                             not supported. Try the real domain by
    907                             setting domain=S.Reals'''))
--> 908             cond_int = U.intersect(cond.as_set())
    909             U = U - cond_int
    910             if cond_int != S.EmptySet:

~/sympy/sympy/logic/boolalg.py in as_set(self)
    167                         with periodic solutions
    168                         '''))
--> 169             return self.subs(reps)._eval_as_set()
    170         else:
    171             raise NotImplementedError("Sorry, as_set has not yet been"

~/sympy/sympy/logic/boolalg.py in _eval_as_set(self)
    786     def _eval_as_set(self):
    787         from sympy.sets.sets import Intersection
--> 788         return Intersection(*[arg.as_set() for arg in self.args])
    789 
    790     def _eval_rewrite_as_Nor(self, *args, **kwargs):

~/sympy/sympy/logic/boolalg.py in <listcomp>(.0)
    786     def _eval_as_set(self):
    787         from sympy.sets.sets import Intersection
--> 788         return Intersection(*[arg.as_set() for arg in self.args])
    789 
    790     def _eval_rewrite_as_Nor(self, *args, **kwargs):

~/sympy/sympy/logic/boolalg.py in as_set(self)
    167                         with periodic solutions
    168                         '''))
--> 169             return self.subs(reps)._eval_as_set()
    170         else:
    171             raise NotImplementedError("Sorry, as_set has not yet been"

~/sympy/sympy/logic/boolalg.py in _eval_as_set(self)
    867     def _eval_as_set(self):
    868         from sympy.sets.sets import Union
--> 869         return Union(*[arg.as_set() for arg in self.args])
    870 
    871     def _eval_rewrite_as_Nand(self, *args, **kwargs):

~/sympy/sympy/logic/boolalg.py in <listcomp>(.0)
    867     def _eval_as_set(self):
    868         from sympy.sets.sets import Union
--> 869         return Union(*[arg.as_set() for arg in self.args])
    870 
    871     def _eval_rewrite_as_Nand(self, *args, **kwargs):

~/sympy/sympy/logic/boolalg.py in as_set(self)
    169             return self.subs(reps)._eval_as_set()
    170         else:
--> 171             raise NotImplementedError("Sorry, as_set has not yet been"
    172                                       " implemented for multivariate"
    173                                       " expressions")

NotImplementedError: Sorry, as_set has not yet been implemented for multivariate expressions

In [10]:                                                                                                                       


```

