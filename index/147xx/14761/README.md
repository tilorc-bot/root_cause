# 14761: nsimplify() not consistent when applied to products and matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14761](https://github.com/sympy/sympy/issues/14761) |
| **State** | open |
| **Labels** | `floats`, `simplify` |
| **Opened** | 2018-05-31 |
| **Updated** | 2019-02-10 |

## Body

Sometimes, when applied to something like `symbolic_var * number`, `nsimplify()` fails to simplify to a "adequate" result, although without a var it does fine:

```python
from sympy import *
var('h')
nsimplify(N(sqrt(3))) # sqrt(3) as expected
nsimplify(h*N(1/2)) # h/2 as expected
nsimplify(h*N(sqrt(3))) # huge rational by h
```
