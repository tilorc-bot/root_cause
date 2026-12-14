# 10257: Memory usage increase constantly even with clear_cache()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10257](https://github.com/sympy/sympy/issues/10257) |
| **State** | open |
| **Labels** | `Performance`, `core.cache` |
| **Opened** | 2015-12-14 |
| **Updated** | 2019-03-20 |

## Body

I am testing sympy for online service purpose. Here is my test code:

```
import sympy
from sympy.core.cache import clear_cache, print_cache
x=sympy.symbols('x')
while True:
    result = sympy.solvers.solve(sympy.sin(x)+sympy.cos(x))
    clear_cache()
```

I am using Ubuntu 14.04 LTS, python2.7.6 and `sympy0.7.6.1` installed by `pip install sympy`
I run this code in terminal `SYMPY_CACHE_SIZE=1000 python test.py`
Then I open another terminal, watch the memory usage of `test.py` and found the memory usage increase constantly.
I have read most issues about `clear_cache()`, but still can't get rid of this problem.

