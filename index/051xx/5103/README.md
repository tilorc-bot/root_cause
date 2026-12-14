# 5103: more autosimplification of exp

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5103](https://github.com/sympy/sympy/issues/5103) |
| **State** | open |
| **Labels** | `Bug`, `functions`, `imported`, `simplify` |
| **Opened** | 2010-07-30 |
| **Updated** | 2021-11-19 |

## Body

```
exp(2*log(x)) already simplifies to x**2; more simplification
can be done if there are other terms which are integers or if
the argument to the log is positive. e.g. 

exp(2*i*log(y)) -> y**(2*i) (where i is an integer)
exp(2*x*log(p)) -> p**(2*x) (where p is positive)
```

Original issue for #5103: http://code.google.com/p/sympy/issues/detail?id=2004
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

