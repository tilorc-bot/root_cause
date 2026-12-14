# 17867: solveset hangs on multinomial with large exponent

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17867](https://github.com/sympy/sympy/issues/17867) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2019-11-10 |
| **Updated** | 2019-11-11 |

## Body

The following takes a long time to solve:

`solveset((x+2)**1000, x, domain=S.Reals)`

`solveset((x+2)**1000000, x, domain=S.Reals)` is much, much worse. The issue is that `_solveset` attempts to fully expand the expression before solving it. Even worse, this result is not even used beyond checking if it is zero. There is some use to expanding small expressions, but not large ones like this.
