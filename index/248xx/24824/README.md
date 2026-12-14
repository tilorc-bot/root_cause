# 24824: system of 4 large, large nonlinear equations hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24824](https://github.com/sympy/sympy/issues/24824) |
| **State** | open |
| **Labels** | `Performance`, `solvers.solve` |
| **Opened** | 2023-03-01 |
| **Updated** | 2023-03-21 |

## Body

Hi all,
I try to solve a non linear equation but it conitnues running since 48 hours now.


```
import sympy as sp

X = sp.MatrixSymbol('X',2,2)
W = sp.MatrixSymbol('W',2,2)
Y = sp.MatrixSymbol('Y',1,2)
W_X = sp.MatMul(W,X.T)

liste = []
for i in range(W_X.shape[0]):
    row = []
    for j in range(W_X.shape[1]):
        row.append(1/(1+sp.exp(-W_X[i,j])))
       
    liste.append(row)
sigmoid = sp.Matrix(liste)

liste = []
for i in range(Y.shape[0]):
    row = []
    for j in range(Y.shape[1]):
        row.append(sp.log(Y[i,j]/(1-Y[i,j])))
    liste.append(row)
log_Y = sp.Matrix(liste)

test = sigmoid.inv()

W2 = sp.MatMul(log_Y,test).as_explicit()

liste = []
for index in range(W2.shape[1]):
    for i in range(W.shape[0]):
        for j in range(W.shape[1]):
            liste.append(W2[index].diff(W[i,j]))
           
           
p = sp.solve(liste,list(W),check=False,manual=True)
```
No errors just running

Do someone have an idea ?

Thanks a lot 
