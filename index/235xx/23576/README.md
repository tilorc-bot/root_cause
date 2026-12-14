# 23576: Sympy can't solve this double angular summation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23576](https://github.com/sympy/sympy/issues/23576) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2022-06-04 |
| **Updated** | 2022-06-04 |

## Body

Hi all,

```
    v     v                         
   ____  ____                       
   ╲     ╲                          
    ╲     ╲                         
     ╲     ╲  ⎛       ⎛2⋅π⋅(i - j)⎞⎞
2⋅   ╱     ╱  ⎜1 - cos⎜───────────⎟⎟
    ╱     ╱   ⎝       ⎝     v     ⎠⎠
   ╱     ╱                          
   ‾‾‾‾  ‾‾‾‾                       
  j = 1 i = 1    

```

In wolfram alpha it comes out correctly as `=v`

`sqrt(sum_i=1^v (sum_j=1^v 2*((((1)*(1))-((1)*(1))cos(2*pi/v*((j-1)-(i-1)))))))`

In sympy it outright gives up.

`sp.sympify('2*Sum(1 - cos(2*pi*(i - j)/v), (i, 1, v))').doit()`

Any thoughts?

Thanks

Craig
