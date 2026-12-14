# 16588: Recognize expressions of matrix derivatives of elementwise function applications

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16588](https://github.com/sympy/sympy/issues/16588) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2019-04-07 |
| **Updated** | 2019-04-07 |

## Body

Deriving elementwise functions applied to matrices by matrices generates a triple index contraction. This has to be transformed to two-indices contractions, so that matrix multiplication lines can be recognized.

For example:
```python
In [7]: expr
Out[7]: 
 T                
a ⋅sin(A*X*B...)⋅b

In [8]: expr[i,j]
Out[8]: 
k - 1  k - 1                                                                              
______ ______                                                                             
╲      ╲                                                                                  
 ╲      ╲        ⎛k - 1  k - 1                                     ⎞                      
  ╲      ╲       ⎜ ___    ___                                      ⎟                      
   ╲      ╲      ⎜ ╲      ╲                                        ⎟                      
    ╲      ╲     ⎜  ╲      ╲    (A)[i₁, i₁]⋅(B)[i₂, i₂]⋅(X)[i₁, i₂]⎟                      
    ╱      ╱  sin⎜  ╱      ╱                                       ⎟⋅(a)[i₁, i]⋅(b)[i₂, j]
   ╱      ╱      ⎜ ╱      ╱                                        ⎟                      
  ╱      ╱       ⎜ ‾‾‾    ‾‾‾                                      ⎟                      
 ╱      ╱        ⎝i₂ = 0 i₁ = 0                                    ⎠                      
╱      ╱                                                                                  
‾‾‾‾‾‾ ‾‾‾‾‾‾                                                                             
i₂ = 0 i₁ = 0                                                                             

In [11]: expr[i,j].diff(X[m, n]).doit()                                                                                                                                                                     
Out[11]: 
 k - 1    k - 1                                                                                                                                                 
________ ________                                                                                                                                               
╲        ╲                                                                                                                                                      
 ╲        ╲       ⎧   ⎛k - 1  k - 1                                     ⎞                                                                                       
  ╲        ╲      ⎪   ⎜ ___    ___                                      ⎟                                                                                       
   ╲        ╲     ⎪   ⎜ ╲      ╲                                        ⎟                                                                                       
    ╲        ╲    ⎪   ⎜  ╲      ╲    (A)[i₁, i₁]⋅(B)[i₂, i₂]⋅(X)[i₁, i₂]⎟                                                                                       
     ╲        ╲   ⎪cos⎜  ╱      ╱                                       ⎟⋅(A)[i₁, m]⋅(B)[n, i₂]⋅(a)[i₁, i]⋅(b)[i₂, j]  for m ≥ 0 ∧ n ≥ 0 ∧ m ≤ k - 1 ∧ n ≤ k - 1
      ╲        ╲  ⎨   ⎜ ╱      ╱                                        ⎟                                                                                       
      ╱        ╱  ⎪   ⎜ ‾‾‾    ‾‾‾                                      ⎟                                                                                       
     ╱        ╱   ⎪   ⎝i₂ = 0 i₁ = 0                                    ⎠                                                                                       
    ╱        ╱    ⎪                                                                                                                                             
   ╱        ╱     ⎪                                                0                                                                   otherwise                
  ╱        ╱      ⎩                                                                                                                                             
 ╱        ╱                                                                                                                                                     
╱        ╱                                                                                                                                                      
‾‾‾‾‾‾‾‾ ‾‾‾‾‾‾‾‾                                                                                                                                               
 i₂ = 0   i₁ = 0                                                                                                                                                
```

Unfortunately SymPy uses the same dummy variables `i₂`, `i₂` for the inner and outer summations. Anyway, `i₂`, `i₂` are repeated three times in the outer summation.

So, handling matrix derivatives with elementwise functions applied to matrices involves the problem of recognizing matrix expressions with summations like:
```python
Sum( ... *A[i, a]*B[i, b]*C[i, c]* ... , (i, ... ))
```

I am currently implementing the case where one of `A`, `B`, `C` is a vector (say `B` for example), which is solved by using `DiagonalizeVector(B)`

What about the other cases? Is there a way to transform this expression into a matrix expression (we can use `HadamardProduct`, `KroneckerProduct`, `DiagonalizeVector` and other matrix-operators).
