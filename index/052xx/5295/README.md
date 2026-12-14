# 5295: Document assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5295](https://github.com/sympy/sympy/issues/5295) |
| **State** | open |
| **Labels** | `Bug`, `Documentation`, `assumptions`, `imported` |
| **Opened** | 2011-02-21 |
| **Updated** | 2021-11-19 |

## Body

I though I had already made this issue, but I can't find it anywhere.  If I really did, please merge the two.

We *really* need to document what our various assumptions mean.  There are tons of confusions through the issues and elsewhere because of confusion as to what exactly things like is_complex, is_bounded, is_number, and is_finite mean.  

I think these should be as docstrings to the Q.assumption objects, if that is possible.

Original issue for #5295: http://code.google.com/p/sympy/issues/detail?id=2196
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #6646, #5294
Original owner: https://code.google.com/u/asmeurer@gmail.com/

