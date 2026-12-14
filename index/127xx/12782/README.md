# 12782: Naming of modules and functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12782](https://github.com/sympy/sympy/issues/12782) |
| **State** | open |
| **Labels** | `Code quality` |
| **Opened** | 2017-06-22 |
| **Updated** | 2019-03-07 |

## Body

The current naming system where modules and functions have the same name makes it tricky to import the modules because functions always take precedence.  This has led to at least two StackOverflow questions:

  - https://stackoverflow.com/q/41214303
  - https://stackoverflow.com/q/22374155

There's a workaround (below), but it still doesn't let you import the module itself, just its members.  So you can't just blanket import a module into some local namespace.

```python
import sympy.printing.pretty as p
p.PrettyPrinter # doesn't work

import sympy.printing.pretty.pretty as p
p.PrettyPrinter # still doesn't work

from sympy.printing.pretty import pretty as p
p.PrettyPrinter # nice try

from sympy.printing.pretty.pretty import PrettyPrinter
PrettyPrinter # finally! -.-
```

I think it would be best to rename the modules at some point to avoid this messy situation (or provide alias modules).
