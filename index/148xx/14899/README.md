# 14899: Indexed.free_symbols includes itself if the base has free symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14899](https://github.com/sympy/sympy/issues/14899) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2018-07-12 |
| **Updated** | 2021-12-17 |

## Body

Upgrading to version 1.2 breaks my code because `Indexed.free_symbols` now includes `{self}` if the base has any free symbols. Is there any reason for this? I think it's quite unintuitive as `a[i]` is not a free symbol if `a` and `i` are defined.

My fix is to filter the free_symbols and drop all Indexed instances. Is there a better way to get te behaviour i need?

Comits that introduced the change:
https://github.com/sympy/sympy/commit/f1dcc8990fe9d39cc21bfe247dbba9b861d588c2
https://github.com/sympy/sympy/commit/327421b6166a797f9d815facaf150b291d6a5d3f
@Upabjojr 
