# 16467: Funtion for directly input sympy expression.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16467](https://github.com/sympy/sympy/issues/16467) |
| **State** | open |
| **Labels** | `Enhancement` |
| **Opened** | 2019-03-28 |
| **Updated** | 2019-03-30 |

## Body

In order to input a long expression in string. I have to use function `simplify` or `expand`, but both of them will vary the original expression more or less.

If it is possible, adding a function like `feed` or `take` or `expression` which can keep the original format and convert the string to sympy expression would be awesome.
