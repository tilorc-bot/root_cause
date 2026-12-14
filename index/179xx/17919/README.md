# 17919: Piecewise_fold with Sum should check for Dummy variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17919](https://github.com/sympy/sympy/issues/17919) |
| **State** | open |
| **Labels** | `concrete`, `functions.elementary.piecewise`, `simplify` |
| **Opened** | 2019-11-18 |
| **Updated** | 2020-04-28 |

## Body

```julia
In [18]: Sum(E**-abs(m-n), (n, 1, oo))                                                                                 
Out[18]: 
  ∞            
 ___           
 ╲             
  ╲    -│m - n│
  ╱   ℯ        
 ╱             
 ‾‾‾           
n = 1          

In [19]: _.rewrite(Piecewise)                                                                                          
Out[19]: 
  ∞                          
_____                        
╲                            
 ╲                           
  ╲   ⎧ -m + n               
   ╲  ⎪ℯ        for m - n ≥ 0
   ╱  ⎨                      
  ╱   ⎪ m - n                
 ╱    ⎩ℯ          otherwise  
╱                            
‾‾‾‾‾                        
n = 1                        

In [20]: piecewise_fold(_)                                                                                             
Out[20]: 
⎧  ∞                         
⎪ ___                        
⎪ ╲                          
⎪  ╲    -m + n               
⎪  ╱   ℯ        for m - n ≥ 0
⎪ ╱                          
⎪ ‾‾‾                        
⎪n = 1                       
⎨                            
⎪  ∞                         
⎪ ___                        
⎪ ╲                          
⎪  ╲    m - n                
⎪  ╱   ℯ          otherwise  
⎪ ╱                          
⎪ ‾‾‾                        
⎩n = 1  
```
The last result pulls the n which is a dummy variable out of the sum. We then get
```julia
In [21]: _.doit()                                                                                                      
Out[21]: 
⎧   ∞     for m - n ≥ 0
⎪                      
⎪  -1  m               
⎨ ℯ  ⋅ℯ                
⎪───────    otherwise  
⎪     -1               
⎩1 - ℯ  
```
which is clearly invalid since the result can not depend on `n`.
