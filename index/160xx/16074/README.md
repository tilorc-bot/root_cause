# 16074: Option to make `sympy.srepr`'s output work with just `import sympy` instead of `from sympy import *`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16074](https://github.com/sympy/sympy/issues/16074) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-02-26 |
| **Updated** | 2019-02-26 |

## Body

Generally speaking, it's bad form to `from X import *` because it's very easy for e.g. different modules to overwrite each others' imports.

Currently, `srepr` makes output that has values like `Mul(pi, Symbol('s'))`. But this output only evaluates correctly if you `from sympy import *`. It would be preferable for it to work with just `import sympy`, or for there to be an option to turn on this behavior.

(Secondarily: is there a reason that the built-in `repr` in python doesn't return `srepr`'s output already? That's what it's supposed to do.)
