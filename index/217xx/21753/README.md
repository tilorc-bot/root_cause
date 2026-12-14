# 21753: Matrix Spectral Decomposition

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21753](https://github.com/sympy/sympy/issues/21753) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2021-07-16 |
| **Updated** | 2021-07-19 |

## Body

I present a method to compute the spectral decomposition of a matrix, which can be an alternative way to compute the matrix functions

If the characteristic polynomial of a matrix ![image](https://user-images.githubusercontent.com/34944973/125943073-2625cb0c-f074-4999-81cc-1133f3864d28.png) can be factored as 
![image](https://user-images.githubusercontent.com/34944973/125943625-e3e78f45-41c0-4a13-b449-c513d309d2ad.png)

A spectral decomposition of a matrix is a decomposition in the form of 
![image](https://user-images.githubusercontent.com/34944973/125943845-11ee3e52-964e-43db-acb6-6d03e9a164a5.png)
where ![image](https://user-images.githubusercontent.com/34944973/125943897-31caa584-922b-4eea-985c-b49124a27d52.png) satisfies the following properties:

1. ![image](https://user-images.githubusercontent.com/34944973/125944963-7c570ce4-bb39-4fe1-9cea-12ef02337f6e.png)
2. Each matrix ![image](https://user-images.githubusercontent.com/34944973/125944722-b78f6849-d578-408e-bc39-2307b779c4bd.png) is a projection matrix to the nullspace of ![image](https://user-images.githubusercontent.com/34944973/125944682-6bf355b3-dd4b-4805-a999-ee285751dc16.png) from the range of ![image](https://user-images.githubusercontent.com/34944973/125944682-6bf355b3-dd4b-4805-a999-ee285751dc16.png)
3. ![image](https://user-images.githubusercontent.com/34944973/125945399-cbcdf77f-9ae8-44f1-861c-5967cc696193.png)


For matrix functions, spectral decomposition can be computed as 
![image](https://user-images.githubusercontent.com/34944973/125943454-5d254cac-67ba-468b-b301-6f1c229805da.png)
and the above case is the special case when `f` is an identity function

Instead of working with spectral decomposition, it's often more convenient to work with the constituents 
![image](https://user-images.githubusercontent.com/34944973/125945273-3b397017-cd1d-4b07-9c77-9e0969461c91.png)
where each `Z_{i, j}` are ![image](https://user-images.githubusercontent.com/34944973/125945860-fc987383-fa44-40fa-9a82-37b0a2477840.png) (Sometimes the factorial term `j!` is combined with `Z_{i, j}` depending on the texts)

Although it looks like each `Z_{i, j}` are unknown at the first place, they can be computed by using the results of known matrix function values like matrix powers, matrix polynomials.
`Z_{i, j}` degenerates to zero matrices if `j` is more larger than the size of the largest jordan block related to `\lambda_i`, but this can't be known from beginning if we begin with characteristic polynomial.

Spectral decomposition is less granular than Jordan decomposition because it can easily be derived from the Jordan decomposition by multiplying some columns of `P` and `P.inv()` but I think that the advantages of this approach lies in the way that this can be computed from interpolation.

But the only problems I'm aware about the naive method is that we need to work with the algebraic closure of the characteristic polynomial, which involves creating a huge domain. But this can be improved. 
(And I got to believe that even though the Jordan decomposition can be computed without working with the splitting field, it may not be avoided for evaluating matrix fuctions because of computing the inverse of `P` in naive way)

```python
from sympy import *
from sympy.polys.matrices import DomainMatrix
from sympy.polys.factortools import dup_factor_list
from functools import reduce


def constituents(A):
    A = DomainMatrix.from_Matrix(A, field=True)
    domain = A.domain
    charpoly = A.charpoly()
    _, factors = dup_factor_list(charpoly, domain)
    
    eigenvalues = {}
    extension_generators = []
    for base, exp in factors:
        degree = len(base) - 1
        if degree == 1:
            eigenvalue = domain.to_sympy(-base[1] / base[0])
            eigenvalues[eigenvalue] = exp
        else:
            l = Dummy('lambda')
            poly = Poly(base, l, domain=domain)
            for i in range(degree):
                eigenvalue = CRootOf(poly, i)
                eigenvalues[eigenvalue] = exp
                extension_generators.append(eigenvalue)
    
    if extension_generators:
        closure = domain.algebraic_field(*extension_generators)
    else:
        closure = domain
    
    eigenvalues = {
        closure.from_sympy(eigenvalue): multiplicity 
        for eigenvalue, multiplicity in eigenvalues.items()}
    
    size = A.shape[0]
    vandermonde = [[closure.zero for _ in range(size)] for _ in range(size)]
    
    i = 0
    for eigenvalue, multiplicity in eigenvalues.items():
        for j in range(multiplicity):
            for k in range(size):
                if k < j:
                    vandermonde[i][k] = closure.zero
                else:
                    vandermonde[i][k] = int(binomial(k, j)) * eigenvalue**(k - j)
            i += 1
    
    vandermonde = DomainMatrix(vandermonde, (size, size), closure)
    vandermonde = vandermonde.transpose()
    
    inverse = vandermonde.inv()
    powers = [A**i for i in range(size)]
    
    result = {}
    i = 0
    for eigenvalue, multiplicity in eigenvalues.items():
        constituent_chain = []
        for _ in range(multiplicity):
            constituent = reduce(DomainMatrix.add, (inverse[i, j] * powers[j] for j in range(size)))
            if constituent != DomainMatrix.zeros((size, size), closure):
                constituent_chain.append(constituent)
            i += 1
        result[eigenvalue] = tuple(constituent_chain)
    
    sympy_result = {}
    for eigenvalue, constituent_chain in result.items():
        constituent_chain = tuple((constituent.to_Matrix() for constituent in constituent_chain))
        sympy_result[closure.to_sympy(eigenvalue)] = constituent_chain
    
    return sympy_result


def evaluate_matrix_function(function, symbol, constituents):
    components = []
    for eigenvalue, constituent_chain in constituents.items():
        for i, constituent in enumerate(constituent_chain):
            component = function.diff((symbol, i)).xreplace({symbol: eigenvalue}) / factorial(i) * constituent
            components.append(component)
            
    return reduce(lambda x, y: x + y, components)
```

Usage:
```
A = Matrix([
    [-4, -5, -3, 1, -2, 0, 1, -2],
    [4, 7, 3, -1, 3, 0, -1, 2],
    [0, -1, 0, 0, 0, 0, 0, 0],
    [-1, 1, 2, -4, 2, 0, -3, 1],
    [-8, -14, -5, 1, -6, 0, 1, -4],
    [4, 7, 4, -3, 3, -1, -3, 4],
    [2, -2, -2, 5, -3, 0, 4, -1],
    [6, 7, 3, 0, 2, 0, 0, 3]])

constituents = constituents(A)
print(constituents)
x = Symbol('x')
evaluate_matrix_function(exp(x), x, constituents)
```

References:
- Carl D. Meyer, Matrix Analysis and Applied Linear Algebra, Ch.7.9
- https://doi.org/10.1109/MSPEC.1964.6500581
