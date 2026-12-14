# 28073: Erronous Symbol's assumption caching in 1.14

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28073](https://github.com/sympy/sympy/issues/28073) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2025-05-16 |
| **Updated** | 2025-06-17 |

## Body

The new version of sympy has modified the assumption setup and is now using `cacheit` for it leading to incorrect assumptions when subclassing Symbols with custom `_eval_is...` for some of the assumptions. For example the following is leading to incorrect `is_real`

```
from sympy import Symbol

class MySymbol(Symbol):

    def __new__(cls, name, real, **kwargs):
        # Create the new Symbol
        # Note: use __xnew__ to bypass sympy caching
        newobj = Symbol.__xnew__(cls, name, **kwargs)
        newobj.real = real
        return newobj
    
    def _eval_is_real(self):
        return self.real

    def _eval_is_imaginary(self):
        return not self._eval_is_real()

a = MySymbol('a', True)
a2 = MySymbol('a', False)

print(a.is_real)  # True
print(a2.is_real)  # Should be False but is True

```




