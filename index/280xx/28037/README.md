# 28037: Weird behaviour of free_symbols when Indexed objects are present in the expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28037](https://github.com/sympy/sympy/issues/28037) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2025-05-05 |
| **Updated** | 2025-05-17 |

## Body

sympy 1.14.0

If an expression contains `Indexed` objects, then `free_symbols` is going to return the `Indexed` objects as well as a phantom symbol whose name is taken from the `IndexedBase` object.

```py
from sympy import *
x = symbols("x")
w = IndexedBase("w")
my_w = symbols("w")

# NOTE: expr does NOT contain my_w
expr = x + w[0] + w[1] + 1

print({t: t.func for t in expr.free_symbols})
# {
#     x: <class 'sympy.core.symbol.Symbol'>,
#     w[0]: <class 'sympy.tensor.indexed.Indexed'>, 
#     w: <class 'sympy.core.symbol.Symbol'>, 
#     w[1]: <class 'sympy.tensor.indexed.Indexed'>
# }
```

Note that phantom symbol `w`, which I didn't include in the expression. Then, if I execute:

```py
expr.has(my_w)
# True
```

This should be False.
