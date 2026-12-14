# 6415: Expr.expand: the result depends on the order in which hints are traversed.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6415](https://github.com/sympy/sympy/issues/6415) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2012-07-01 |
| **Updated** | 2021-11-19 |

## Body

Expr.expand invokes the corresponding `_eval_expand_*` methods consecutively.  This yields different results depending on the order in which `_eval_expand_*` are invoked.  For an example, consider the following tests from test_complex.py:
```
exp(I*x+y).expand(complex=True) == exp(y)*cos(x)+I*sin(x)*exp(y)
```
expand would produce either `exp(y)*(cos(x) + I*sin(x)) or exp(y)*cos(x)+I*sin(x)*exp(y)` depending on the order the hints are traversed.  Obviously, the two results are the same in sense that they simplify to the same expression; however, they are different as expressions.

The current workaround is to sort the hints in Expr.expand, which fixes the order in which the `_eval_expand_*` methods are invoked.  I believe this solution may safely live in SymPy for quite some time.  However, a better approach should eventually be adopted.

Original issue for #6415: http://code.google.com/p/sympy/issues/detail?id=3316
Original author: https://code.google.com/u/113563971733801156517/

