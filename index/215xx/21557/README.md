# 21557: Summation of geometric series with non-real exponent does not evaluate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21557](https://github.com/sympy/sympy/issues/21557) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2021-06-01 |
| **Updated** | 2021-06-01 |

## Body

From SO:
https://stackoverflow.com/questions/67789161/converge-of-a-symbolic-infinite-series

It seems that `summation` is unable to recognise a geometric series if the coefficient of the index variable in the exponent is non-real:
```python
In [42]: s = Sum(2**(-k)*exp(I*k), (k, 1, oo))

In [43]: s
Out[43]: 
  ∞           
 ___          
 ╲            
  ╲    -k  ⅈ⋅k
  ╱   2  ⋅ℯ   
 ╱            
 ‾‾‾          
k = 1         

In [44]: s.doit()
Out[44]: 
  ∞           
 ___          
 ╲            
  ╲    -k  ⅈ⋅k
  ╱   2  ⋅ℯ   
 ╱            
 ‾‾‾          
k = 1         

In [45]: s.rewrite(exp).powsimp(deep=True)
Out[45]: 
  ∞                   
 ___                  
 ╲                    
  ╲    -k⋅log(2) + ⅈ⋅k
  ╱   ℯ               
 ╱                    
 ‾‾‾                  
k = 1                 

In [46]: s.rewrite(exp).powsimp(deep=True).doit()
Out[46]: 
  ∞                   
 ___                  
 ╲                    
  ╲    -k⋅log(2) + ⅈ⋅k
  ╱   ℯ               
 ╱                    
 ‾‾‾                  
k = 1                 

In [47]: Sum(x**k, (k, 1, oo)).doit().subs(x, exp(I - log(2)))
Out[47]: 
     ⅈ    
    ℯ     
──────────
  ⎛     ⅈ⎞
  ⎜    ℯ ⎟
2⋅⎜1 - ──⎟
  ⎝    2 ⎠

In [48]: Sum(x**k, (k, 1, oo)).doit().subs(x, exp(I - log(2))).n()
Out[48]: 0.0283939952189359 + 0.592837620697943⋅ⅈ

In [49]: s.n()
Out[49]: 0.0283939952189359 + 0.592837620697943⋅ⅈ
```
A simpler example:
```python
In [55]: Sum(2**(k*(I-1)), (k, 1, oo)).doit()
Out[55]: 
  ∞              
 ___             
 ╲               
  ╲    k⋅(-1 + ⅈ)
  ╱   2          
 ╱               
 ‾‾‾             
k = 1 
```
