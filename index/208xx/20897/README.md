# 20897: Comparison of unevaluated expression throws TypeError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20897](https://github.com/sympy/sympy/issues/20897) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2021-02-02 |
| **Updated** | 2021-03-16 |

## Body

While working on https://github.com/sympy/sympy/pull/20754, I encountered an error in the computation of

```py
def test_issue_13332():
    assert limit(sqrt(30)*5**(-5*x - 1)*(46656*x)**x*(5*x + 2)**(5*x + 5*S.Half) *
                (6*x + 2)**(-6*x - 5*S.Half), x, oo) == Rational(25, 36)
```
after modifying a certain condition in the code. Changing
https://github.com/sympy/sympy/blob/fe6242e80e32fb594a4444f599f017161e29605a/sympy/core/mul.py#L1884
to `if coeff.is_number` started throwing `TypeError: cannot determine truth value of Relational` 

Digging into the issue a bit more, it can be reproduced by -

```py
IPython console for SymPy 1.8.dev (Python 3.8.5-64-bit) (ground types: gmpy)

In [1]: a = (5*log(5)/(-6*log(6) - 5*log(5) + 6*log(2) + 6*log(3)) + 1)

In [2]: a.evalf()
Out[2]: 0.e-125

In [3]: if a > S.Zero:
   ...:     print("X")
   ...: 
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-3-70499ffef0ec> in <module>
----> 1 if a > S.Zero:
      2     print("X")
      3 

~/sympy/sympy/core/relational.py in __bool__(self)
    396 
    397     def __bool__(self):
--> 398         raise TypeError("cannot determine truth value of Relational")
    399 
    400     def _eval_as_set(self):

TypeError: cannot determine truth value of Relational
```
This seems like another independent bug to me. The error arises on adding the `+ 1` to `a`. Without that at the end, the expression does not throw any error.
