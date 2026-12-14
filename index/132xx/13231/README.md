# 13231: Codegen matrix output order not deterministic

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13231](https://github.com/sympy/sympy/issues/13231) |
| **State** | open |
| **Labels** | `utilities.codegen` |
| **Opened** | 2017-08-31 |
| **Updated** | 2017-08-31 |

## Body

I'm trying to get multiple matrix output from codegen. It almost works, but the output arguments are in random order, which makes the functions unusable.   

I can't seem to work around the issue neither with explicit Eq ("The first argument must be a sympy expression"), nor with with argument_sequence ("Argument list didn't specify...").

(Given that the rhs is an ordered list, can the same order be kept on output args?)

```
from sympy import *
from sympy.utilities.codegen import codegen

m1=Matrix([1,2,3])
m2=Matrix([4,5,6])

codegen([  ("bug",  [m1, m2] )],
             to_files=True,
             prefix="bug",
             language="C")  # output arg. order not deterministic
```
