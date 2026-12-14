# 14195: Sum(1/(sqrt(m) + sqrt(m-1)), (m, 1, n)).doit() doesn't work

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14195](https://github.com/sympy/sympy/issues/14195) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2018-02-14 |
| **Updated** | 2019-02-26 |

## Body

```
>>> Sum(1/(sqrt(m) + sqrt(m-1)), (m, 1, n)).doit()
  n                 
 ____               
 ╲                  
  ╲         1       
   ╲  ──────────────
   ╱         _______
  ╱   √m + ╲╱ m - 1 
 ╱                  
 ‾‾‾‾               
m = 1               
>>> Sum(radsimp(1/(sqrt(m) + sqrt(m-1))), (m, 1, n)).doit()
√n
```

