# 14891: And expression from sympify appears out of order

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14891](https://github.com/sympy/sympy/issues/14891) |
| **State** | open |
| **Labels** | `codegen`, `logic` |
| **Opened** | 2018-07-10 |
| **Updated** | 2021-08-11 |

## Body

Is there any reason the print  of the And expression become out of order?

```
In [1]: import sympy
In [2]: sympy.sympify('And(C > foo(1, 2, 3), b <= bar(2, 3, 4))')
(b <= bar(2, 3, 4)) & (C > foo(1, 2, 3))
```
I understand for & it's equivalent, but if for && context during say a element-wise evaluation, won't it be undesirable if the order actually matter where the short-cutting behavior is not the same as the original input?

This is on 1.1.1 on Linux.

