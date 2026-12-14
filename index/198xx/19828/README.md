# 19828: Use more simpler formula for symbolic real_root

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19828](https://github.com/sympy/sympy/issues/19828) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2020-07-23 |
| **Updated** | 2020-11-18 |

## Body

```python3
from sympy import *

x = Symbol('x', real=True)
n = Symbol('n', integer=True)
real_root(x, n)
```
`real_root` gives a complicated formula like
<img width="277" src="https://user-images.githubusercontent.com/34944973/88256316-f18fac00-ccf5-11ea-9e5a-1a7d43eaca5a.png">
But I think that it can be further simplified like
<img width="275" alt="스크린샷 2020-07-23 오후 3 10 23" src="https://user-images.githubusercontent.com/34944973/88256574-a5913700-ccf6-11ea-860f-c65ba0e9ec22.png">

I may also expect `real_root` to assume x to be real valued, such that we can raise errors for inputs like `real_root(I, 3)`.

