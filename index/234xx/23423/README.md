# 23423: Partial derivative of symbolic matrix 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23423](https://github.com/sympy/sympy/issues/23423) |
| **State** | open |
| **Labels** | `matrices.expressions`, `tensor` |
| **Opened** | 2022-04-25 |
| **Updated** | 2022-06-15 |

## Body

Hi,
I hope to calculate the partial derivative of a symbolic matrix as follow:
```
Theta = MatrixSymbol('Theta', 12, 24) 
X_k=MatrixSymbol('X_k', 24, 1)
x_s = MatrixSymbol('x_k+1,', 12, 1)
x_tilde=x_s-Theta*X_k
J = x_tilde.transpose()*x_tilde
simplify(diff(J, Theta_hat))
```
Then I got:
![Screenshot from 2022-04-25 20-41-57](https://user-images.githubusercontent.com/31180040/165091319-b95e3026-ca48-4deb-b175-895848a51ebe.png)

The result seems weird. I am wondering if I do something wrong? Any help?
