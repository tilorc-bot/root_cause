# 17685: "noncommutative scalars in MatMul are not supported"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17685](https://github.com/sympy/sympy/issues/17685) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2019-10-02 |
| **Updated** | 2019-10-02 |

## Body

Greetings,

I'm new to SymPy, and I am using SymPy for matrix manipulation and encountered the "noncommutative scalars in MatMul are not supported" error on the line `expr6 = MatMul(expr5, T_col)`. I noticed that there has been an update to v1.4 which has generated this error. v1.3 did not raise this error. Is there another way to go about this in v1.4? Thanks!


```python
from sympy import *
import sympy as sp
sp.interactive.printing.init_printing(use_latex=True)

import numpy as np

x,x1,x2,h = sp.symbols('x,x1,x2,h') # Define x, h (convective heat transfer coefficient)
                                  
T1,T2,T_oo,K1,K2 = sp.symbols('T1,T2,T_oo,K1,K2') #T_oo (external reference temperature).
```
   
Define terms as functions of x:
```python
N1 = sp.Function('N1')(x)
N2 = sp.Function('N2')(x)
```

Define Matrices:
```python
N_row = Matrix([[N1,N2]]) # Use two brackets to specify row vector.
K_col = Matrix([K1,K2])
dN_col = Matrix([N1.diff(x), N2.diff(x)])
dN_row = Matrix([[N1.diff(x), N2.diff(x)]])
T_col = Matrix([T1,T2])
h_mat = Matrix(([h,0],[0,0]))
```
display terms:

```python
display(N_row)
display(K_col)
display(dN_col)
display(dN_row)
display(T_col)
display(h_mat)
print('-------------')
```
expr1
```python
expr1 = MatMul(N_row, K_col, evaluate=False) # We use MatMul because evaulate = False
display(expr1)
```

expr2, simplify Expr1:

```python
def build_diag(i,j):
    if i == j:
        return ((N_row @ K_col))
    else:
        return 0
        
expr2 = Matrix(2,2,build_diag)
display(expr2)
```

expr3

```python
expr3 = MatMul(dN_col, dN_row)
display(expr3)
```

expr4

```python
expr4 = MatMul(expr2, expr3)
display(expr4)
```

expr5 (define part of the integral)

```python
print('---expr5----')
expr5 = Integral(expr4, (x,x1,x2))
display(expr5)
```
 
expr6

```python
print('---expr6----')
expr6 = MatMul(expr5, T_col)
display(expr6)
```

expr7

```python
print('---expr7----')
expr7 = MatMul(h_mat,T_col)
display(expr7)
```

expr8

```python
print('---expr8----')
expr8 = -MatMul((h*T_oo),Matrix([1,0]))
display(expr8)
```

expr9

```python
print('---expr9----')
expr9 = MatAdd(expr6, expr7) 
display(expr9)
````

expr10

```python
print('---expr10---')
expr10 = MatAdd(expr9, expr8)
display(expr10)
```

