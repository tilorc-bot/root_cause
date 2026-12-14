# 21836: Wrong number of terms by `nseries`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21836](https://github.com/sympy/sympy/issues/21836) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2021-08-07 |
| **Updated** | 2021-08-09 |

## Body

```py
In [26]: a = (2 + 5/w)**(S(5)/2)*exp((-1 - 5/w)*log(5) + log(1/w)/w + 5*log(2 + 5/w)/w - 6*log(2 + 6/w)/w + 6*log(6)/w)/(2 + 6/w)**(S(5)/2)

In [27]: a.nseries(w, n=6)
Out[27]: 
                         2             3          
5⋅√30   √30⋅w   127⋅√30⋅w    1021⋅√30⋅w     ⎛ 7/2⎞
───── + ───── - ────────── + ─────────── + O⎝w   ⎠
 216     432      233280       6998400            

In [28]: a.series(w)
Out[28]: 
                         2             3               4                5        
5⋅√30   √30⋅w   127⋅√30⋅w    1021⋅√30⋅w    529321⋅√30⋅w    4786841⋅√30⋅w     ⎛ 6⎞
───── + ───── - ────────── + ─────────── - ───────────── + ────────────── + O⎝w ⎠
 216     432      233280       6998400      12597120000     377913600000
```

The cause of this is [this line](https://github.com/sympy/sympy/blob/4dcadb8bd625f835e645684964c690847991ebda/sympy/core/mul.py#L1900) - 
```py
In [6]: p = ((2 + 6/w)**(-S(5)/2)).series(w)

In [7]: q = ((2 + 5/w)**(S(5)/2)).series(w)

In [8]: p*q
Out[8]: 
⎛    5/2         7/2          9/2          11/2        ⎞ ⎛                                    3/2         5/2       7/2       9/2         11/2        ⎞
⎜√6⋅w      5⋅√6⋅w      35⋅√6⋅w      35⋅√6⋅w        ⎛ 6⎞⎟ ⎜25⋅√5   25⋅√5   15⋅√5   √5⋅√w   √5⋅w      3⋅√5⋅w      √5⋅w      √5⋅w      9⋅√5⋅w        ⎛ 6⎞⎟
⎜─────── - ───────── + ────────── - ─────────── + O⎝w ⎠⎟⋅⎜───── + ───── + ───── + ───── - ─────── + ───────── - ─────── + ─────── - ────────── + O⎝w ⎠⎟
⎝  216        1296       15552         31104           ⎠ ⎜  5/2     3/2    2⋅√w     2        40        1000       2000     10000      400000          ⎟
                                                         ⎝ w       w                                                                                  ⎠

In [9]: _.expand()
Out[9]: 
                            2           3          
25⋅√30   25⋅√30⋅w   85⋅√30⋅w    47⋅√30⋅w     ⎛ 7/2⎞
────── + ──────── - ───────── + ───────── + O⎝w   ⎠
 216       1296       15552       31104
 ```
 Possibly some sort of recursive handling is needed to ensure sufficient number of terms
