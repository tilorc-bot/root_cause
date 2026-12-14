# 21742: DomainMatrix Jordan Normal Form

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21742](https://github.com/sympy/sympy/issues/21742) |
| **State** | open |
| **Labels** | `domainmatrix`, `matrices` |
| **Opened** | 2021-07-14 |
| **Updated** | 2026-05-07 |

## Body

I've drafted a Jordan Normal Form computation for DomainMatrix based on the 
"Carl D. Meyer, Matrix Analysis and Applied Linear Algebra Ch 7.7 ~ Ch 7.8"

I think that it uses different algorithm and could be more inefficient in nature, but as long as there is no references about the mathematical details of the `jordan_form` sympy was using, I don't think that it would be easy to develop the algorithm further, but it can be worth trying to find a proof of it.

There are still lots of open places to improve this algorithm
First is to avoid lots of repetitive computations of `pow`, `nullspace`, `rref`, 
and the second is to improve `DomainMatrix.convert_to` since I think that it doesn't work well with `FiniteExtension` over certain domains like gaussian rationals, fraction fields, which can be more general problem not only for usage of this.
However, I'm afraid that the first optimization can make the code more difficult to comprehend, so I'll keep the inefficient version now to see how this works and how this improves the decidability problems.

The method works in the following:

![image](https://user-images.githubusercontent.com/34944973/125584026-733bc01a-5427-42ea-bb4e-4a296f153031.png) denotes the range of a matrix 
![image](https://user-images.githubusercontent.com/34944973/125584075-ad00fc0d-d336-45c2-93c0-433c941452e2.png) denotes the nullspace of a matrix

For each eigenvalues ![image](https://user-images.githubusercontent.com/34944973/125581196-ba35b234-f08d-4822-a87d-066868aa8e08.png) of the matrix ![image](https://user-images.githubusercontent.com/34944973/125581229-eea3765b-bc2f-4391-b4d1-10a4545c4a43.png):

1. Set ![image](https://user-images.githubusercontent.com/34944973/125581286-26ee4d15-a145-4bbd-bc25-40e9041fb4a7.png)
2. Find the nilpotent index ![image](https://user-images.githubusercontent.com/34944973/125581362-ba4facee-953d-49a7-898b-eac578a5231d.png) where ![image](https://user-images.githubusercontent.com/34944973/125581446-d3bc095a-b60d-4d42-a192-91b934511b78.png) is satisfied.
3. Find the list of basis ![image](https://user-images.githubusercontent.com/34944973/125581584-6d15a12f-d42a-4d34-a370-db54e857f60b.png) where each ![image](https://user-images.githubusercontent.com/34944973/125581955-f907426f-fdcd-40be-a976-12f26789f19e.png) satisfies
   - ![image](https://user-images.githubusercontent.com/34944973/125582754-6c187212-8917-435d-807d-8c5159d3c8d0.png)
   - ![image](https://user-images.githubusercontent.com/34944973/125582785-7d09d112-f1e3-4459-9ba1-8f8766506ecf.png)
   - ...
   - ![image](https://user-images.githubusercontent.com/34944973/125582875-a8a46cb5-8568-4e69-b76d-32c81ab8f9e9.png)
   - ![image](https://user-images.githubusercontent.com/34944973/125582916-8150be03-6e69-4cf7-b6ea-fdac9903ef05.png)

   Size of each ![image](https://user-images.githubusercontent.com/34944973/125584896-e5cf9c7e-069b-4198-a3c8-586df7874c93.png) is the number of jordan blocks of size `i + 1`

4. For each ![image](https://user-images.githubusercontent.com/34944973/125583530-7b861145-8652-4403-9b81-2b04d183ccbd.png), Find the particular solution of ![image](https://user-images.githubusercontent.com/34944973/125584296-4d7e4258-3bfc-4f90-91ff-3a5429996383.png) (which is guaranteed to exist since each ![image](https://user-images.githubusercontent.com/34944973/125584449-cd36de2d-43fd-4650-9e51-ca833d7bef95.png)), and ![image](https://user-images.githubusercontent.com/34944973/125584698-12322ede-2926-496b-9762-3e758312155b.png) is now the generalized eigenvector that can be used to build the jordan chain ![image](https://user-images.githubusercontent.com/34944973/125585275-4f88cd7b-9fab-4ecd-980d-4afc41a71dde.png)

5. Now each jordan chains can be horizontally stacked to build `P`

```python3
from sympy import *
from sympy.polys.matrices import DomainMatrix
from sympy.polys.factortools import dup_factor_list
from sympy.polys.agca.extensions import FiniteExtension
from functools import reduce


def basic_cols(A):
    """Find basic columns of $A$ that spans $R(A)$ by gaussian elimination"""
    _, pivots = A.rref()
    basic_cols = [A[:, p] for p in pivots]
    return reduce(DomainMatrix.hstack, basic_cols)


def basic_cols_independent(A, B):
    """Find basic columns of $B$ that are linearly independent of the columns of $A$"""
    temp = A.hstack(B)
    _, pivots = temp.rref()
    basic_cols = [temp[:, p] for p in pivots if p >= A.shape[1]]
    if basic_cols:
        return reduce(DomainMatrix.hstack, basic_cols)
    return DomainMatrix.zeros((A.shape[0], 0), A.domain)


def particular_solution(A, b):
    """Find a particular solution $x$ of $A x = b$ by gaussian elimination if $b \in R(A)$"""
    aug = A.hstack(b)
    rref, pivots = aug.rref()
    sol = {}
    for i, j in enumerate(pivots):
        if j >= A.shape[1]:
            continue
        sol[j] = {0: rref[i, -1].element}
    return DomainMatrix(sol, (A.shape[1], 1), b.domain)


def intersection_basis(A, B):
    """Compute the basis of $N(A) \cap R(B)$"""
    X = basic_cols(B)
    V = (A * X).nullspace().transpose()
    return X * V
    

def jordan_chain(L, x, i):
    """Compute the jordan chain $L^{i-1} x, \cdots, L x, x$"""
    jordan_chain = [x]
    for k in range(i):
        jordan_chain.append(L * jordan_chain[-1])
    jordan_chain.reverse()
    jordan_chain = reduce(DomainMatrix.hstack, jordan_chain)
    return jordan_chain


def rank(A):
    """Compute the matrix rank"""
    _, pivots = A.rref()
    return len(pivots)


def jordan_form(A):
    """Compute jordan structure of DomainMatrix"""
    charpoly = A.charpoly()
    n, _ = A.shape
    domain = A.domain
    _, factors = dup_factor_list(charpoly, domain)
    l = Symbol('lambda')
    
    algebraic_jordan_structure = []
    for base, exp in factors:
        mod = Poly.from_list(base, l, domain=domain)
        extension = FiniteExtension(mod)
        
        # Set $L = A - \lambda I$
        L = A.convert_to(extension) - extension(l) * DomainMatrix.eye(n, extension)
        
        # Find nilpotent index
        for k in range(n):
            if rank(L**k) == rank(L**(k + 1)):
                break
        
        # Compute the list $S_0, \cdots, S_{k-1}$ where
        # $S_{k-1} = R(L^{k-1}) \cap N(L)$
        # $S_{k-1} \cup S_{k-2} = R(L^{k-2}) \cap N(L)$
        # $\vdots$
        # $S_{k-1} \cup S_{k-2} \cup \cdots \cup S_{1} = R(L) \cap N(L)$
        # $S_{k-1} \cup S_{k-2} \cup \cdots \cup S_{1} \cup S_{0} = N(L)$
        S_list = [intersection_basis(L, L**(k - 1))]
        for i in range(1, k):
            BV = intersection_basis(L, L**(k - i - 1))
            Y = reduce(DomainMatrix.hstack, S_list)
            S = basic_cols_independent(Y, BV)
            S_list.append(S)
        S_list.reverse()
        
        # Build jordan chains with respect to each generalized eigenvectors
        # By solving $L^{i} x = b$ for each $b \in S_{i}$
        # And build jordan chain $L^{i-1} x, \cdots, L x, x$
        jordan_chains = []
        for i, S in reversed(tuple(enumerate(S_list))):
            for j in range(S.shape[1]):
                x = particular_solution(L**i, S[:, j])
                jordan_chains.append(jordan_chain(L, x, i))

        algebraic_jordan_structure.append((extension, mod, jordan_chains))
    return algebraic_jordan_structure


def jordan_form_to_sympy(algebraic_jordan_structure):
    """Convert the result of the jordan structure to sympy matrix"""
    J = []
    P = []
    for extension, mod, jordan_chains in algebraic_jordan_structure:
        l = mod.gens[0]
        degree = mod.degree()
        
        eigenvals = roots(mod, l)
        if len(eigenvals) != degree:
            eigenvals = [CRootOf(mod, l, idx) for idx in range(degree)]

        jordan_chains = [jordan_chain.to_Matrix() for jordan_chain in jordan_chains]
        for eigenval in eigenvals:
            for jordan_chain in jordan_chains:
                jordan_chain = jordan_chain.xreplace({l: eigenval})
                P.append(jordan_chain)
                jordan_block = Matrix.jordan_block(jordan_chain.shape[1], eigenval)
                J.append(jordan_block)
                
    P = Matrix.hstack(*P)
    J = BlockDiagMatrix(*J).as_explicit()
    return P, J


def DOM_jordan_form(A):
    A = DomainMatrix.from_Matrix(A)
    A = A.to_field()
    algebraic_jordan_structure = jordan_form(A)
    P, J = jordan_form_to_sympy(algebraic_jordan_structure)
    return P, J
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

P, J = DOM_jordan_form(A)
```
