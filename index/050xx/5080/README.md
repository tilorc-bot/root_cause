# 5080: lambert simplifications

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5080](https://github.com/sympy/sympy/issues/5080) |
| **State** | open |
| **Labels** | `Bug`, `functions`, `imported`, `simplify` |
| **Opened** | 2010-07-15 |
| **Updated** | 2021-11-19 |

## Body

```
There are a few simplifications of LambertW that have been added:

exp(LambertW(x)) -> x/LambertW(x)
log(LambertW(x)) -> log(x) - LambertW(x)
Lambert(-pi/2) -> I*pi/2
```

Original issue for #5080: http://code.google.com/p/sympy/issues/detail?id=1981
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

