# 19691: error in summation function usage

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19691](https://github.com/sympy/sympy/issues/19691) |
| **State** | open |
| **Labels** | `concrete`, `floats` |
| **Opened** | 2020-07-03 |
| **Updated** | 2021-10-19 |

## Body

`import sympy as sp`
`def erf(i,k):`
`	sum = 0.5*sp.erf(pow(2,0.5)*(4*i+1)*k/8) - 0.5*sp.erf(pow(2,0.5)*(4*i-1)*k/8)`
`	return sum`
`x = sp.Symbol('x')`
`y = 2`
`z1 = erf(x,y)`
`z = sp.summation(z1,(x,-sp.oo,sp.oo))`
`print('z',z)`

When I sum this from minus infinity to infinity, I get an error 'RecursionError: maximum recursion depth exceeded'. But i do this with Maple, i can get 0.5045784950. So ...... ?
