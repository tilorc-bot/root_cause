# 9338: lambdify behaves differently with module or module name inputs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9338](https://github.com/sympy/sympy/issues/9338) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2015-04-23 |
| **Updated** | 2015-04-23 |

## Body

Here's a small test case that illustrates the problem:

```
import numpy as np
from sympy.abc import a
from sympy.utilities.lambdify import lambdify

expr = abs(a)

func_numpy_name = lambdify((a,), expr, modules=['numpy'])
func_numpy_mod = lambdify((a,), expr, modules=[np])

x = np.array([-1, 2])
print func_numpy_name(x)
print func_numpy_mod(x)
```

The output is:

```
[1 2]
Traceback (most recent call last):
  File "test.py", line 12, in <module>
    print func_numpy_mod(x)
  File "<string>", line 1, in <lambda>
NameError: global name 'Abs' is not defined
```

The function created using `modules=['numpy']` works fine, while the function created with `modules=[np]` fails. This may be related to #9334, but I'm not sure.

