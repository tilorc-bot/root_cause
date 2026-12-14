# 9914: Logic And works but when changed to Xor it will give NameError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9914](https://github.com/sympy/sympy/issues/9914) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2015-09-13 |
| **Updated** | 2019-03-20 |

## Body

Here is example code.

```
from sympy import *

eq = 'And(term1, term2)'  # This works
eq = 'Xor(term1, term2)'  # This doesn't work
y = S(eq, locals={'term1': Symbol('term1'), 'term2': Symbol('term2')})
FF = lambdify(('term1', 'term2'), y)
values = [1, 1]
xx = FF(*values)
print xx

xx = FF(*values)
File "<string>", line 1, in <lambda>
NameError: global name 'Xor' is not defined
```

