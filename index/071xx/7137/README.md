# 7137: Product().doit().simplify() raises OverflowError: cannot convert float infinity to integer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7137](https://github.com/sympy/sympy/issues/7137) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2013-09-29 |
| **Updated** | 2019-04-16 |

## Body

```
>>> k = symbols('k', integer=True, positive=True)
>>> Pr = Product((k*(k +  1) + 1 + I)/(k*(k + 1) + 1 - I), (k,0,oo))
>>> T = Pr.doit() 
>>> assert T.simplify() == -1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/pape/sympy/sympy/core/expr.py", line 2921, in simplify
    return simplify(self, ratio, measure)
  File "/home/pape/sympy/sympy/simplify/simplify.py", line 3714, in simplify
    short = shorter(short, factor_terms(short), expand_power_exp(expand_mul(short)))
  File "/home/pape/sympy/sympy/core/exprtools.py", line 981, in factor_terms
    return do(expr)
  File "/home/pape/sympy/sympy/core/exprtools.py", line 977, in do
    *[do(a) for a in p.args])
  File "/home/pape/sympy/sympy/core/exprtools.py", line 950, in do
    newargs = tuple([do(i) for i in args])
  File "/home/pape/sympy/sympy/core/exprtools.py", line 950, in do
    newargs = tuple([do(i) for i in args])
  File "/home/pape/sympy/sympy/core/exprtools.py", line 978, in do
    rv = _keep_coeff(cont, p, clear=clear, sign=sign)
  File "/home/pape/sympy/sympy/core/mul.py", line 1574, in _keep_coeff
    if r == int(r):
  File "/home/pape/sympy/sympy/core/expr.py", line 215, in __int__
    r = self.round(2)
  File "/home/pape/sympy/sympy/core/expr.py", line 3051, in round
    mag_first_dig = _mag(x)
  File "/home/pape/sympy/sympy/core/expr.py", line 3123, in _mag
    mag_first_dig = int(ceil(C.Float(mpf_log(xpos._mpf_, 53))/log(10)))
OverflowError: cannot convert float infinity to integer
```

Original issue for #7137: http://code.google.com/p/sympy/issues/detail?id=4038
Original author: https://code.google.com/u/118279007905392951376/

