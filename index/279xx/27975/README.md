# 27975: Improve hypersimp

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27975](https://github.com/sympy/sympy/issues/27975) |
| **State** | open |
| **Labels** | `simplify`, `solvers.rsolve` |
| **Opened** | 2025-04-20 |
| **Updated** | 2025-04-23 |

## Body

The `hypersimp(f, k)` function does not handle some of the hypergeometric cases correctly & produces `None` as the result.

For example,
```python
from sympy import *
from sympy.abc import *


print(hypersimp(2**(-n - 1)*binomial(n + 1, k) - binomial(n, k)/2**n, k))
```
Output: None

But expected is `-(-k + n + 1)*(2*k - n + 1)/((k + 1)*(-2*k + n + 1))`

And also it calculates the ratio by `subs()` method, which may be slow & unnecessary to do.

*Orginally discussed by @oscarbenjamin in https://github.com/sympy/sympy/pull/27931#issuecomment-2813303800*
