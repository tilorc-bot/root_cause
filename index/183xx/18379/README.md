# 18379: Type hint for sympify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18379](https://github.com/sympy/sympy/issues/18379) |
| **State** | open |
| **Labels** | `mypy` |
| **Opened** | 2020-01-18 |
| **Updated** | 2021-10-15 |

## Body

Maybe someone who knows more about mypy than me can answer this. How do we define the type of the return value of `sympify`?

I tried this as a start:
```diff
diff --git a/sympy/core/sympify.py b/sympy/core/sympify.py
index 627c520355..848949cbea 100644
--- a/sympy/core/sympify.py
+++ b/sympy/core/sympify.py
@@ -79,8 +79,8 @@ def _convert_numpy_types(a, **sympify_args):
                                'is not implemented' % a)
 
 
-def sympify(a, locals=None, convert_xor=True, strict=False, rational=False,
-        evaluate=None):
+def sympify(a: Any, locals=None, convert_xor=True, strict=False, rational=False,
+        evaluate=None) -> 'Basic':
     """Converts an arbitrary expression to a type that can be used inside SymPy.
 
     For example, it will convert Python ints into instances of sympy.Integer,
```
Then mypy complains that sometimes sympify returns a list which is true because `sympify([a, b])` becomes `[sympify(a), sympify(b)]`. I can change it to `Union[Basic, List[Basic]]` but that doesn't work because it needs to apply recursively.

Here's a smaller mypy example:
```python
from typing import List, Union

TYPE = Union[int, List["TYPE"]]

def f(x) -> TYPE:
    if isinstance(x, list):
        return [f(y) for y in x]
    else:
        return int(x)
```
That shows what I want to do which is define the type recursively but mypy gives:
```console
$ mypy c.py 
c.py:3: error: Cannot resolve name "TYPE" (possible cyclic definition)
Found 1 error in 1 file (checked 1 source file)
```
It seems not to be possible to do this:
https://github.com/python/mypy/issues/731
