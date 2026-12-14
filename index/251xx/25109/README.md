# 25109: Found an error while attempting to perform rational number calculation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25109](https://github.com/sympy/sympy/issues/25109) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2023-05-05 |
| **Updated** | 2023-05-06 |

## Body

The exp and code as follow, the answer should be 3-2*sqrt(2); I tried the version of 1.8, 1.11.1 and 1.12rc1, all versions of the output are zero.
```python
from sympy import parse_expr
tmpExp = '((-3 + 2*sqrt(2))**2012)*((2*sqrt(2) + 3)**2011)'
exp = parse_expr(tmpExp)
print(exp)
(-3 + 2*sqrt(2))**2012*(2*sqrt(2) + 3)**2011
print(exp.nsimplify())
0
```
