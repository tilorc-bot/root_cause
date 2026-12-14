# 7126: Integral should be able to solve "sophomore's dream"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7126](https://github.com/sympy/sympy/issues/7126) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2013-09-22 |
| **Updated** | 2019-04-16 |

## Body

```
> integrate(x**x, (x, 0, 1)) 
should yield -(sum((-n)**-n, (n, 0, 1))) == 0.7834305107... (i.e., the "sophomore's dream" theorem) but instead gives 1/2, along with an incorrect "manualintegrate" result in terms of gamma fcns. 

Similarly, 
> integrate(x**(-x), (x, 0, 1)) gives -Inf instead of 1.291285997.

I realize these are relatively obscure, but thought i would pass it along in case it was representative of any larger error.
```

Original issue for #7126: http://code.google.com/p/sympy/issues/detail?id=4027
Original author: https://code.google.com/u/sbmehta/

