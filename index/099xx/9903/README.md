# 9903: Matrix..eigenvals() and Matrix..eigenvects() should follow the same order

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9903](https://github.com/sympy/sympy/issues/9903) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2015-09-09 |
| **Updated** | 2016-03-18 |

## Body

I am using SymPy 0.7.6.1 32 bit.
My sample code: 

from sympy import *
from scipy import linalg as sp

def get_outer_product(vector):
    length = len(vector)

```
outer_product = [[0 for x in range(length)] for x in range(length)]

for i in range(0, length):
    for j in range(0, length):
        if i == j:
            outer_product[i][j] = 0
            continue
        outer_product[i][j] = vector[i] * vector[j]
return outer_product
```

def test():
    hadamard_matrix = sp.hadamard(8)
    sum_of_outer_products = [map(sum, zip(_t)) for t in zip(get_outer_product(hadamard_matrix[0]), get_outer_product(hadamard_matrix[2]))]
    sum_of_outer_products = [map(sum, zip(_t)) for t in zip(sum_of_outer_products, get_outer_product(hadamard_matrix[4]))]

```
sum_of_outer_products_sympy_matrx = Matrix(sum_of_outer_products)
evals = sum_of_outer_products_sympy_matrx.eigenvals()
evecs = sum_of_outer_products_sympy_matrx.eigenvects()
print evals
print evecs
```

Output:

{5: 3, -3: 5}
[(-3, 5, [Matrix([
[-1],
[ 1],
[ 0],
[ 0],
[ 0],
[ 0],
[ 0],
[ 0]]), Matrix([
[ 0],
[ 0],
[-1],
[ 1],
[ 0],
[ 0],
[ 0],
[ 0]]), Matrix([
[ 0],
[ 0],
[ 0],
[ 0],
[-1],
[ 1],
[ 0],
[ 0]]), Matrix([
[ 1],
[ 0],
[-1],
[ 0],
[-1],
[ 0],
[ 1],
[ 0]]), Matrix([
[ 1],
[ 0],
[-1],
[ 0],
[-1],
[ 0],
[ 0],
[ 1]])]), (5, 3, [Matrix([
[1],
[1],
[1],
[1],
[0],
[0],
[0],
[0]]), Matrix([
[1],
[1],
[0],
[0],
[1],
[1],
[0],
[0]]), Matrix([
[-1],
[-1],
[ 0],
[ 0],
[ 0],
[ 0],
[ 1],
[ 1]])])]

Issue:

Matrix..eigenvals() and Matrix..eigenvects() do not store the eigenvalues in the same order. It should be same (ascending preferred) for consistency.

