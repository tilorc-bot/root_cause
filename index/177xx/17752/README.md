# 17752: Crashes on sympy.physics.quantum.shor.period_find

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17752](https://github.com/sympy/sympy/issues/17752) |
| **State** | open |
| **Labels** | `physics.quantum` |
| **Opened** | 2019-10-17 |
| **Updated** | 2019-10-18 |

## Body

Have a simple run like this:

`period_find(7, 15)`

It will crash on the line :

`qbitArray = arr + start`

It seems Python 3.7.3 does not like the syntax.

I made a local change to fix that, but the next crash will be on this line:

`circuit = CMod(t, a, N)*circuit`

