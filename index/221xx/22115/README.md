# 22115: Unused code/syntax error in matexpr

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22115](https://github.com/sympy/sympy/issues/22115) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2021-09-18 |
| **Updated** | 2021-09-21 |

## Body

It seems like the following code will not work (and therefore is probably not tested). Subject to something really clever that I cannot figure out:
https://github.com/sympy/sympy/blob/97d5a89674c5e0b384f787d21e05bdcca1859f87/sympy/matrices/expressions/matexpr.py#L931-L942

Especially, `self.first` and `self.second` is not defined. Should it be `self.first_pointer` and `self.second_pointer`?

@Upabjojr 
