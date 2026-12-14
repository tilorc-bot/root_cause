# 23549: Printing order

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23549](https://github.com/sympy/sympy/issues/23549) |
| **State** | open |
| **Labels** | `interactive`, `printing` |
| **Opened** | 2022-05-27 |
| **Updated** | 2022-09-07 |

## Body

Sympy 1.10.1

Note: I'm trying this on a Jupyter Notebook!

`LatexPrinter` and `StrPrinter` behave differently when `init_printing(order="none")` is set. A couple of things to note:

1. `order="none"` is currently undocumented.
2. Looking at the source code `sympy/printing/printer.py` inside the method ` _as_ordered_terms`, if `order="none"` is provided then the printer should print the arguments with the order they are stored inside `args`.

Let's try a couple of things: first, `init_printing()` with default options. Here we can see that `StrPrinter` and `LatexPrinter` output the arguments with the same order (lexographic order).

```python
from sympy import *
init_printing()
var("x, y, z")
expr = x * y + sin(x)**2 - 1 + z / y
print("expr.args", expr.args)
# out: expr.args (-1, sin(x)**2, x*y, z/y)
print("expr", expr)
# out: expr x*y + sin(x)**2 - 1 + z/y
display(expr)
# out: x*y + sin(x)**2 - 1 + z/y
```

Let's now set `init_printing(order="none")`. `LatexPrinter` will correctly show the arguments as they are stored in `args`, whereas `StrPrinter` is still using a lexographic order.

```python
from sympy import *
init_printing(order="none")
var("x, y, z")
expr = x * y + sin(x)**2 - 1 + z / y
print("expr.args", expr.args)
# out: expr.args (-1, sin(x)**2, x*y, z/y)
print("expr", expr)
# out: expr x*y + sin(x)**2 - 1 + z/y
display(expr)
# out: -1 + sin(x)**2 + x*y + z/y
```

It would be really useful to document `order="none"` and implement a consistent behavior across printers.
