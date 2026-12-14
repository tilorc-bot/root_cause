# 27036: Error in aseries implementation for besselk

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27036](https://github.com/sympy/sympy/issues/27036) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2024-09-06 |
| **Updated** | 2024-09-06 |

## Body

              @anutosh491 I have now fixed the `e.is_zero` case. Also added tests for this and the e<0 case.

```
In [1]: besselk(1,cos(x)).as_leading_term(x)
Out[1]: besselk(1, 1)

In [2]: besselk(3,1/x).as_leading_term(x)
Out[2]: 
       -1 
       ───
        x 
√2⋅√π⋅ℯ   
──────────
      ___ 
     ╱ 1  
2⋅  ╱  ─  
  ╲╱   x  

In [9]: besselk(3,1/sin(x)).as_leading_term(x)
Out[9]: 
       -1 
       ───
        x 
√2⋅√π⋅ℯ   
──────────
      ___ 
     ╱ 1  
2⋅  ╱  ─  
  ╲╱   x  


```
Unsure about the last one, since it disagrees with @arnabnandikgp 's implementation of `besselk._eval_aseries`
```
In [8]: besselk(3,1/sin(x)).series(x, n=1).expand().removeO()
Out[8]: 
        -1    
       ────── 
       sin(x) 
√2⋅√π⋅ℯ       
──────────────
      ________
     ╱   1    
2⋅  ╱  ────── 
  ╲╱   sin(x)
```

_Originally posted by @Kishore96in in https://github.com/sympy/sympy/pull/25664#discussion_r1746013661_
            
