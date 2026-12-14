# 14412: Sum(binomial(n, m)*sin(m*x)*cos((n-m)*x), (m, 0, n)).doit()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14412](https://github.com/sympy/sympy/issues/14412) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2018-03-07 |
| **Updated** | 2021-10-19 |

## Body

```python
>>> pprint(Sum(binomial(n, m)*sin(m*x)*cos((n-m)*x), (m, 0, n)).doit())
  n                               
 ____                             
 ╲                                
  ╲                            ⎛n⎞
   ╲  sin(m⋅x)⋅cos(x⋅(-m + n))⋅⎜ ⎟
   ╱                           ⎝m⎠
  ╱                               
 ╱                                
 ‾‾‾‾                             
m = 0
```

Summation simplification using `T(m)` and `T(n-m)` can be helpful, where `T(m)` is the `mth Term` (in the summation).

Solving this by the above simplification, the result should be
```
 n - 1         
2     ⋅sin(n⋅x)
```
