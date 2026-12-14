# 20022: Wrong answer for   (0/x).subs(x,0)    and   (x/y).subs(x,0).subs(y,0)   

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20022](https://github.com/sympy/sympy/issues/20022) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-08-30 |
| **Updated** | 2020-09-09 |

## Body

These should be nan.

This is correctly set to nan substituting y before x:
`(x/y).subs(y,0).subs(x,0) `

Probably because   `(x/y).subs(x,0)`    is set to 0 although we do not know the value of y, while `(x/y).subs(y,0)`  is set to `zoo*x`
