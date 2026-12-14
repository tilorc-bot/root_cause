# 16620: Slow factor(x^n-1, modulus=2) computation for some "difficult" n

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16620](https://github.com/sympy/sympy/issues/16620) |
| **State** | open |
| **Labels** | `Performance`, `polys` |
| **Opened** | 2019-04-10 |
| **Updated** | 2019-04-30 |

## Body

Python 3.7.3 
```python
from sympy import *
import time
x = Symbol('x')
start = time.time()
d = factor(x**17+1, domain='FF(2)')
stop = time.time()
dl = d.args
print(dl)
print('Time {}'.format(stop-start))
```

It takes me about 12 min on home PC.
The same thing happens when n=31.
For example, the Maxima software has no such behaviour.
