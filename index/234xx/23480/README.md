# 23480: solve might fail when Abs is involved

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23480](https://github.com/sympy/sympy/issues/23480) |
| **State** | open |
| **Labels** | `functions`, `functions.elementary.piecewise`, `solvers.solve` |
| **Opened** | 2022-05-10 |
| **Updated** | 2022-05-10 |

## Body

This issue has come up from this [SO question](https://stackoverflow.com/questions/72180262/how-to-solve-this-equation-involving-an-absolute-term-in-sympy).

```python
from sympy import *
x = symbols('x', real=True)
solve(Abs(2 + 36/(x - 2)) - 6)
```

```
---------------------------------------------------------------------------
NotImplementedError                       Traceback (most recent call last)
Input In [24], in <cell line: 5>()
      1 from sympy import *
      3 x = symbols('x', real=True)
----> 5 solve(Abs(2 + 36/(x - 2)) - 6)

File ~/blablabla/lib/python3.9/site-packages/sympy/solvers/solvers.py:965, in solve(f, *symbols, **flags)
    963 for e in fi.find(Abs):
    964     if e.has(*symbols):
--> 965         raise NotImplementedError('solving %s when the argument '
    966             'is not real or imaginary.' % e)
    968 # arg
    969 fi = fi.replace(arg, lambda a: arg(a).rewrite(atan2).rewrite(atan))

NotImplementedError: solving Abs(2 + 36/(x - 2)) when the argument is not real or imaginary.
```

Tested with Sympy 1.10.1
