# 5448: Match p**(s-x) for s!=x should return p=x

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5448](https://github.com/sympy/sympy/issues/5448) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2011-05-08 |
| **Updated** | 2021-11-19 |

## Body

```
(p**(s-x)).match(1) == {p:1} #for s=Wild('s', exclude=[x])
```
A first draft patch for this issue is provided (although commented) for revision and comments in patch for issue #5446 .

Only two test fails, one provided by me, and the problem is that this patch changes the output of simplify (adding minus sign at the beginning) and one related to the evaluation of an infinite sum in which a division by zero is raised.

Original issue for #5448: http://code.google.com/p/sympy/issues/detail?id=2349
Original author: https://code.google.com/u/113978530372034429162/
Referenced issues: #5446
Original owner: https://code.google.com/u/113978530372034429162/

