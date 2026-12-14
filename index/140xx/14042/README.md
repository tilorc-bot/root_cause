# 14042: integrate(cos(x), (x, 0, oo)) does not return divergent

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14042](https://github.com/sympy/sympy/issues/14042) |
| **State** | open |
| **Labels** | `Could Close`, `Documentation`, `calculus`, `integrals`, `integrals.definite` |
| **Opened** | 2018-01-30 |
| **Updated** | 2019-07-14 |

## Body

`>>> integrate(cos(x), (x, 0, oo))`
`<-1, 1>`

I don't know what `<-1, 1>` means, but surely the correct answer is that it is divergent

`>>> integrate(cos(x), (x, -oo, oo))`
` <-2, 2>`
Which is inconsistent with the above

I think it would be better if evaluations of integrals/series/products/... were split into 2 steps:

1. First, try to determine convergence, and to return divergent or unknown if so determined
2. If convergent, try to evaluate. If the evaluation is successful then return the evaluation, and if the evaluation was unsuccessful then return that the expression is convergent but the evaluation failed 
