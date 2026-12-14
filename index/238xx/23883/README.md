# 23883: Suggestion: Improve tensorproduct to account for indices string

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23883](https://github.com/sympy/sympy/issues/23883) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2022-08-07 |
| **Updated** | 2022-08-07 |

## Body

Hello,

If possible I would like to make an improvement suggestion:

I would like to do $E_{ij}E{ji}$ which is the definition of a double dot product.

I have the following code
```
import sympy as sp
e = sp.MatrixSymbol('e',3,3)
E = sp.Matrix(e)
result1 = sp.tensorcontraction( sp.tensorproduct(E, E), (0, 2), (1,3)) # should multiply E_ij E_ij and then contract the axis i with i, and j with j
```

However, the above will lead to an erroneous results. 

The syntax that will lead to a correct result is:
`result1 = sp.tensorcontraction( sp.tensorproduct(E, E.T), (0, 2), (1,3))`
or
`result1 = sp.tensorcontraction( sp.tensorproduct(E, E), (0, 3), (1,2))`

I guess, the `tensorproduct` is doing $E_{ijji}$. 

I think a syntax similar to `einsum` would be highly beneficial for this case, something like:
`result1 = sp.tensorcontraction( sp.tensorproduct("ij,ji", E, E), (0, 2), (1,3))`

Additionally, if possible, a question: If I want to perform the contraction $T_{ijmn} T_{mnkl}$
I will do a `tensorcontraction` of  a `tensorproduct`. Inside the `tensorproduct` function would the indices come out as: $T_{ijmnmnjk}$ and perform the contraction in `(2,4), (3,5)` or something else ?

Kind regards
