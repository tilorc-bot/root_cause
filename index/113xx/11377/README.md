# 11377: Suggestion: rewrite power to N as sum

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11377](https://github.com/sympy/sympy/issues/11377) |
| **State** | open |
| **Labels** | `concrete`, `core` |
| **Opened** | 2016-07-11 |
| **Updated** | 2019-03-14 |

## Body

What about this:

``` python
In [1]: var("N", positive=True, integer=True)
Out[1]: N

In [2]: (1+x)**N
Out[2]: 
       N
(x + 1) 

In [3]: _.rewrite(Sum)
Out[3]: 
       N
(x + 1) 
```

Instead of leaving the last expression identical, return this form:

```
  N         
 ____       
 ╲          
  ╲    i ⎛N⎞
   ╲  x ⋅⎜ ⎟
   ╱     ⎝i⎠
  ╱         
 ╱          
 ‾‾‾‾       
i = 0 
```

