# 17690: Parsing exponential towers of obfuscated 2s fails depending on obfuscation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17690](https://github.com/sympy/sympy/issues/17690) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2019-10-03 |
| **Updated** | 2019-10-04 |

## Body

The following succeeds:

```
from sympy.parsing.sympy_parser import parse_expr
parse_expr('(i/i+i/i)**(i/i+i/i)**(i/i+i/i)**(i/i+i/i)', {'i': 1j})
```

And so does this:

```
from sympy.parsing.sympy_parser import parse_expr
parse_expr('(i/i+i/i)**2**(i/i+i/i)**(i/i+i/i)**(i/i+i/i)', {'i': 1j})
```

But this one raises a 'complex exponentiation error':

```
from sympy.parsing.sympy_parser import parse_expr
parse_expr('(i/i+i/i)**(i/i+i/i)**(i/i+i/i)**(i/i+i/i)**(i/i+i/i)', {'i': 1j})
```
