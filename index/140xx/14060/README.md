# 14060: Sympy requires includes runtests but is not packaged

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14060](https://github.com/sympy/sympy/issues/14060) |
| **State** | open |
| **Labels** | `Uncategorised`, `utilities` |
| **Opened** | 2018-02-01 |
| **Updated** | 2019-03-11 |

## Body

When importing sympy for deployment on AWS using pip, the sympy.utilities.runtests gets included but is not available resulting in a runtime error.

Eg. 
from sympy.matrices import Matrix

stack trace:
`
Traceback (most recent call last):
....
    from sympy.matrices import Matrix
  File ".../virtualenv/dedupe/sympy/__init__.py", line 57, in <module>
    from .core import *
  File ".../virtualenv/dedupe/sympy/core/__init__.py", line 8, in <module>
    from .expr import Expr, AtomicExpr, UnevaluatedExpr
  File ".../virtualenv/dedupe/sympy/core/expr.py", line 6, in <module>
    from .evalf import EvalfMixin, pure_complex
  File ".../virtualenv/dedupe/sympy/core/evalf.py", line 28, in <module>
    from sympy.utilities.iterables import is_sequence
  File ".../virtualenv/dedupe/sympy/utilities/__init__.py", line 18, in <module>
    from .runtests import test, doctest
ImportError: No module named runtests
`
