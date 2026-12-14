# 16662: Wrong: is_constant() on piecewise function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16662](https://github.com/sympy/sympy/issues/16662) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise` |
| **Opened** | 2019-04-16 |
| **Updated** | 2019-04-16 |

## Body

Calling `is_constant()` on a piecewise defined function can lead to wrong results. It may even return a different value on every call:

```python
>>> import sympy as sp                                                                                                                                                             
>>> a, b = sp.symbols("a, b")                                                                                                                                                      
>>> some_piecewise_fct = sp.Piecewise((0, a < b), (1, True))                                                                                                                       
>>> [some_piecewise_fct.is_constant() for _ in range(10)]                                                                                                                                                                                                                                                                                                  
[True, True, True, False, False, False, True, False, True, False]                                                                                                                  
```

Here is my understanding why this happens:

First a fast check is done in  [is_constant()](https://github.com/sympy/sympy/blob/88f7236a418a04e6c49e3443167f8759dfb0b06c/sympy/core/expr.py#L615) by inserting numeric values (zero and one) for all free symbols. For this example, the numerical check can rule out the const-ness of the expression in about half the cases, depending if `a` is set to 0, and `b` to 1, or vice-versa. Which case is chosen is random, because the order of the `free_symbols` set is random. This explains the random return value, but is not the core of the problem.

If the quick-check is inconclusive, const-ness is checked  [using derivatives](https://github.com/sympy/sympy/blob/88f7236a418a04e6c49e3443167f8759dfb0b06c/sympy/core/expr.py#L653).
However the derivative of  `some_piecewise_fct` w.r.t. `a` and `b`  is (incorrectly?) equal to zero, [computed here](https://github.com/sympy/sympy/blob/88f7236a418a04e6c49e3443167f8759dfb0b06c/sympy/functions/elementary/piecewise.py#L401).
Mathematically it is undefined at `a==b`. Thus, incorrectly the `is_constant()` function returns `True` in this case.

I can see two possible fixes:
1. change the derivative of piecewise to be undefined at the jump
2. override the `is_constant` function for piecewise functions and handle the case explicitly

