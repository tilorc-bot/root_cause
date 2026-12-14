# 14677: use multipledispatch in domains module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14677](https://github.com/sympy/sympy/issues/14677) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-04-30 |
| **Updated** | 2019-02-10 |

## Body

As you have now multipledispatch bundled, probably Domain.convert_from_Foo() methods could be reimplemented as overloaded convert_from().

