# 25825: `Limit, Sum, Integral` does not accept `evaluate` keyword argument

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25825](https://github.com/sympy/sympy/issues/25825) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2023-10-25 |
| **Updated** | 2023-10-26 |

## Body

https://github.com/sympy/sympy/pull/25798#discussion_r1370522005

```
Sum(x, evaluate=False)
# TypeError: Basic.__new__() got an unexpected keyword argument 'evaluate'
Integral(x, evaluate=False)
# TypeError: Basic.__new__() got an unexpected keyword argument 'evaluate'
Limit(x, evaluate=False)
# Limit.__new__() got an unexpected keyword argument 'evaluate'
```
