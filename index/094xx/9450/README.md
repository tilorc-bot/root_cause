# 9450: Not aligned Sympy's nice pritting of division

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9450](https://github.com/sympy/sympy/issues/9450) |
| **State** | open |
| **Labels** | `printing.pretty` |
| **Opened** | 2015-05-31 |
| **Updated** | 2022-04-30 |

## Body

http://stackoverflow.com/q/30197808/1524913

I'm trying to nice print some divisions with Sympy but I noticed it didn't display aligned.

```
import sympy
sympy.init_printing(use_unicode=True)

sympy.pprint(sympy.Mul(-1, sympy.Pow(-5, -1, evaluate=False), evaluate=False))
# Output:
# -1 
# ───
#  -5  # Note that "-5" is displayed slightly more on the right than "-1".
```

Reason/fix for this?

**EDIT:** I did a lot of reverse-engineering using `inspect.getsource` and `inspect.getsourcefile` but it didn't really help out in the end.

Pretty Printing in Sympy seems to be relying on the _Prettyprinter by Jurjen Bos_.

```
import sympy

from sympy.printing.pretty.stringpict import *

sympy.init_printing(use_unicode=True)

prettyForm("-1")/prettyForm("-5")
# Displays:
# -1
# --
# -5
```

So it does display aligned, but I can't get it to use unicode.

The PrettyPrinter is called from the file `sympy/printing/pretty/pretty.py` in the method `PrettyPrinter._print_Mul` which simply `return prettyForm.__mul__(*a)/prettyForm.__mul__(*b)` with, I thought, `a` and `b` simply being `['-1']` and `['-5']` but it wouldn't work.

