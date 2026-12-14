# 26431: The assumption in `FunctionClass` breaks subclassing `UndefinedFunction` with 3 args since SymPy 1.11

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26431](https://github.com/sympy/sympy/issues/26431) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2024-03-31 |
| **Updated** | 2024-04-01 |

## Body

In https://github.com/sympy/sympy/blob/master/sympy/core/function.py, the following lines in `class FunctionClass`

```python
        # When __init__ is called from UndefinedFunction it is called with
        # just one arg but when it is called from subclassing Function it is
        # called with the usual (name, bases, namespace) type() signature.
        if len(args) == 3:
            namespace = args[2]
            if 'eval' in namespace and not isinstance(namespace['eval'], classmethod):
                raise TypeError("eval on Function subclasses should be a class method (defined with @classmethod)")
```

introduced by #23526 breaks the following minimal working example of subclassing `UndefinedFunction` with 3 args since SymPy 1.11:

```python
from sympy import sympify, MatrixExpr
from sympy.core.function import AppliedUndef, UndefinedFunction

class MatrixFunction(UndefinedFunction):
    """ Like a MatrixSymbol, but for functions. """
    def __new__(mcl, name, m, n, **kwargs):
        cls = super().__new__(mcl, name, (AppliedUndef, MatrixExpr), {}, **kwargs)
        cls.shape = sympify(m, strict=True), sympify(n, strict=True)
        return cls

MatrixFunction('f', 3, 2)
```

The error is:

```
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[4], line 1
----> 1 MatrixFunction('f', 3, 2)

File ....../sympy/core/function.py:194, in FunctionClass.__init__(cls, *args, **kwargs)
    192 if len(args) == 3:
    193     namespace = args[2]
--> 194     if 'eval' in namespace and not isinstance(namespace['eval'], classmethod):
    195         raise TypeError("eval on Function subclasses should be a class method (defined with @classmethod)")

TypeError: argument of type 'int' is not iterable
```

which will not error if one changes the args from `name, m, n` to e.g. `name, shape`, and is the indication the assumption is not robust for all cases.

See pygae/galgebra#495 for the original issue.

I wonder if a better way to trigger the validation can be found, or any more idiomatic suggestions for the use case are welcome.
