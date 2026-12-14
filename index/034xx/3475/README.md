# 3475: f.match(p*g(q*x)) fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#3475](https://github.com/sympy/sympy/issues/3475) |
| **State** | open |
| **Labels** | `Bug`, `Could Close`, `core`, `imported` |
| **Opened** | 2007-09-25 |
| **Updated** | 2021-11-19 |

## Body

bc.. When I did the Cos -> cos transition, this stopped working:
# assert f.match(p_g(q_x)) == {p: 1, g: cos, q: 5}

but all the other tests pass, so I committed and commented out this test. I
don't know how to fix it easily. But I suggest to move all the other
functions first and then fix it.

p. Original issue for "#3475":https://github.com/sympy/sympy/issues/3475: "http://code.google.com/p/sympy/issues/detail?id=376":http://code.google.com/p/sympy/issues/detail?id=376

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

