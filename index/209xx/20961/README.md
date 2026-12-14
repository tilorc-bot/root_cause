# 20961: Complete Singular Value Decomposition

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20961](https://github.com/sympy/sympy/issues/20961) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2021-02-15 |
| **Updated** | 2021-02-17 |

## Body

Currently sympy has function returning condensed form of singular value decomposition. I was thinking of also implementing the complete SVD algorithm, because for some applications you may require the complete decomposition.
The code I've implemented is not working for some Matrices. If somebody could point out where I am going wrong that would be very helpful

``` python
def complete_singular_value_decomposition(A):
    AH = A.H
    m, n = A.shape
    if m >= n:
        
        U, S = (A * AH).diagonalize()  
        
        Singular_vals = S.diagonal()           
        Singular_vals = [sqrt(x) for x in Singular_vals]        
        
        U, _ = U.QRdecomposition()        
        
        V, S = (AH * A).diagonalize()

        Singular_vals = S.diagonal()      
        
        Singular_vals = [sqrt(x) for x in Singular_vals]        
        S = diag(Singular_vals, unpack=True)
        
        V,_ = V.QRdecomposition()       
    
    else:
        
        V, S = (AH * A).diagonalize()

        Singular_vals = S.diagonal()      
        
        Singular_vals = [sqrt(x) for x in Singular_vals]
        
        V,_ = V.QRdecomposition()   
        
        U, S = (A * AH).diagonalize()  
        
        Singular_vals = [sqrt(x) for x in Singular_vals]        
        S = diag(Singular_vals, unpack=True)
        
        U, _ = U.QRdecomposition()

    return U, S, V
```

``` python
In [1]:  C = Matrix([
                    [4, -2, 0], 
                    [-2, 3, 2], 
                    [0, 2, 2]])
          U,S,V = complete_singular_value_decomposition(C)
          assert V * V.T == eye(V.rows)
          assert (V.T * V) == eye(V.cols)
          assert (U.T * U) == eye(U.rows)
          assert(U * U.T) == eye(U.cols)
          assert U * S * V.T == C

Out [1]:

```

``` python
In [2]:  A = Matrix([[1, 2], [2, 1]])
          U, S, V = complete_singular_value_decomposition(A)
          assert V * V.T == eye(V.rows)
          assert (V.T * V) == eye(V.cols)
          assert (U.T * U) == eye(U.rows)
          assert(U * U.T) == eye(U.cols)
          pprint(U * S * V.T)
          U * S * V.T == A

Out [2]:

          ⎡2  1⎤
          ⎢    ⎥
          ⎣1  2⎦
          False

```
