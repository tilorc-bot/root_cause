# 8074: autowrap raise WindowsError on windows 7

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8074](https://github.com/sympy/sympy/issues/8074) |
| **State** | open |
| **Labels** | `utilities.autowrap` |
| **Opened** | 2014-09-22 |
| **Updated** | 2019-03-24 |

## Body

The following code raise WindowsError on windows 7

```
from sympy import *
x, y = symbols("x, y")
e = x**2 + y**2

from sympy.utilities.autowrap import autowrap
func = autowrap(e, tempdir="c:\\temp")
```

The reason is `subprocess.check_output()` can't find `f2py` command. The problem can be solved by modify following code:

```
check_output(command, stderr=STDOUT)
```

to

```
check_output(command, stderr=STDOUT, shell=True)
```

