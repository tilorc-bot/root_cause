# 12432: sympy.core.basic.Basic.replace does not permit type casting if result is numerically equal to original expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12432](https://github.com/sympy/sympy/issues/12432) |
| **State** | open |
| **Labels** | `core`, `floats` |
| **Opened** | 2017-03-27 |
| **Updated** | 2019-03-11 |

## Body

Replacement is only performedif `new != expr` (see https://github.com/sympy/sympy/blob/master/sympy/core/basic.py#L1393). This behavior prevents the user from performing replacements such as

```
int_expr = expr.replace(lambda x: isinstance(x, Float), lambda x: Integer(x))
```

The purpose of equality checking is unclear, but if it serves a deeper purpose, I will happily close the issue.
