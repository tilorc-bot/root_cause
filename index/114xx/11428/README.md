# 11428: cse doesn't seem to get all subexpressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11428](https://github.com/sympy/sympy/issues/11428) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2016-07-24 |
| **Updated** | 2019-03-13 |

## Body

I was looking at the result of cse here:

![selection_020](https://cloud.githubusercontent.com/assets/276007/17085277/482d4e6a-5189-11e6-86d3-a654946a7fdc.jpg)

and noticed that I saw several repeated expressions, like b_21 \* b_31 and omega_nm \* zeta_nm.

Shouldn't these be pulled out as subexpressions?

