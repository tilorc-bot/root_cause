# 16793: solveset is perhaps oversimplifying

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16793](https://github.com/sympy/sympy/issues/16793) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2019-05-09 |
| **Updated** | 2019-05-16 |

## Body

When computing a solution for a surd within a numerical expression, `solveset` appears to add in factoring of the surd. This can add a lot of time when the argument is large. `solve` does not do so and returns much more quickly with an unsimplified surd:
```
>>> solve(z,surds[0])
[-sqrt(494780809584713239924897123795467407048970073445360407198353838952892466)
, sqrt(494780809584713239924897123795467407048970073445360407198353838952892466)
]
>>> solveset(z,surds[0])
{-3253006644823572288469*sqrt(46756602478563333774770976706), 325300664482357228
8469*sqrt(46756602478563333774770976706)}

>>> nfloat(_)
{-7.03406574880213e+35, 7.03406574880213e+35}
>>> nfloat(surds[0])
7.03406574880213e+35
>>> surds[0].args[0]
494780809584713239924897123795467407048970073445360407198353838952892466
>>> factorint(_)
{2: 1, 19: 1, 445187: 1, 4274029139: 2, 761110076471: 2, 2763865313521315866601: 1}
```
So solveset factored out the squares:
```
>>> 4274029139*761110076471
3253006644823572288469
```
