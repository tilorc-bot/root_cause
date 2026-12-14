# 9087: Expressions are not iterable anymore in 0.7.6

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9087](https://github.com/sympy/sympy/issues/9087) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2015-03-03 |
| **Updated** | 2019-03-22 |

## Body

Hi,

I noticed a difference in behavior between 0.7.5 and 0.7.6 (with pip), when checking if an expression depends on some symbol. The following code was working on 0.7.5:

``` python
from sympy import *
x, y = symbols('x y')
expr = x*y
print x in expr
```

but on 0.7.6 I get the following error:

``` python
TypeError: argument of type 'Mul' is not iterable
```

This can be easily fixed with "print x in expr.atoms()", but as this was not mentioned in the release notes (or did I miss something?), I just wanted to signal it.

Thanks for your great work!
Julien.

