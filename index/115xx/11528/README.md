# 11528: factor_list is not able to check const which is not a `number`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11528](https://github.com/sympy/sympy/issues/11528) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2016-08-18 |
| **Updated** | 2019-03-13 |

## Body

```
In [1]: factor_list(sqrt(pi) ,x)
Out[1]: (1, [(1, 1/2), (π, 1/2)])

In [2]: factor_list(pi*sqrt(pi) ,x)
Out[2]: (1, [(1, 3/2), (π, 3/2)])

In [7]: factor_list(sqrt(y) ,x)
Out[7]: (1, [(y, 1/2)])

```

Ans should be: 

```
In [ ]:  factor_list(sqrt(pi) ,x)
Out[ ]: (√π, [])

In [ ]:  factor_list(pi*sqrt(pi) ,x)
Out[ ]: 
⎛ 3/2    ⎞
⎝π   , []⎠


In [ ]: factor_list(sqrt(y) ,x)
Out[ ]: (sqrt(y), [])

```

