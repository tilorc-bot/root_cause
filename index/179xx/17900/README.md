# 17900: BlockMatrix multiplication result simplification

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17900](https://github.com/sympy/sympy/issues/17900) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2019-11-14 |
| **Updated** | 2019-11-17 |

## Body

When I was doing BlockMatrix multiplication, I found that the result could not be simplified.
Example shows as follows.
The result of the multiplication should be Identity.
<img width="489" alt="Screenshot 2019-11-13 at 10 27 00 PM" src="https://user-images.githubusercontent.com/44243908/68824397-bd42f680-0664-11ea-9288-53b20d28ef7a.png">

