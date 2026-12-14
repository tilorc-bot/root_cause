# 25403: Benchmark symbolic matrix example

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25403](https://github.com/sympy/sympy/issues/25403) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-07-21 |
| **Updated** | 2023-07-21 |

## Body

The two matrices below make good examples for benchmarking SymPy's matrices performance and what we can do to improve it with `DomainMatrix` and with some of the recently added functionality (gh-25367, gh-25346, gh-25336) as well as currently open PRs (gh-25395 and gh-25369) and some other PRs that I plan to submit shortly.

These two example matrices come originally from the SymPy mailing list (I have just renamed the symbols):
https://groups.google.com/g/sympy/c/UMangNuUxDs/m/WEpgONTJAQAJ

```python
# https://groups.google.com/g/sympy/c/UMangNuUxDs/m/WEpgONTJAQAJ

from sympy import Symbol, Matrix,I

a, b, c, d, e, f, g = symbols('a:g')

M1 = Matrix([
    [-a*(c + 1) - b*(d + 1),                                      0,                                      0,                                                      0,                                      0,                    a*c,                                                       0,                                0,                                      0,                                                      0,                    b*d,                                0,                                                      0,                                0,                                0, 0],
    [                     0, -a*c/2 - a*(c + 1)/2 - b*(d + 1) - I*e,                                    I*g,                                                      0,                                      0,                      0,                                                       0,                                0,                                      0,                                                      0,                      0,                              b*d,                                                      0,                                0,                                0, 0],
    [                     0,                                    I*g, -a*(c + 1) - b*d/2 - b*(d + 1)/2 - I*f,                                                      0,                                      0,                      0,                                                       0,                              a*c,                                      0,                                                      0,                      0,                                0,                                                      0,                                0,                                0, 0],
    [                     0,                                      0,                                      0, -a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 - I*(e + f),                                      0,                      0,                                                       0,                                0,                                      0,                                                      0,                      0,                                0,                                                      0,                                0,                                0, 0],
    [                     0,                                      0,                                      0,                                                      0, -a*c/2 - a*(c + 1)/2 - b*(d + 1) + I*e,                      0,                                                       0,                                0,                                   -I*g,                                                      0,                      0,                                0,                                                      0,                                0,                              b*d, 0],
    [       a*(c + 1) - b*d,                                      0,                                      0,                                                      0,                                      0, -a*c - b*d - b*(d + 1),                                                     I*g,                                0,                                      0,                                                   -I*g,                   -b*d,                                0,                                                      0,                                0,                                0, 0],
    [                     0,                                      0,                                      0,                                                      0,                                      0,                    I*g, -a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 - I*(-e + f),                                0,                                      0,                                                      0,                   -I*g,                                0,                                                      0,                                0,                                0, 0],
    [                     0,                                      0,                              a*(c + 1),                                                      0,                                      0,                      0,                                                       0, -a*c - b*d/2 - b*(d + 1)/2 - I*f,                                      0,                                                      0,                      0,                             -I*g,                                                      0,                                0,                                0, 0],
    [                     0,                                      0,                                      0,                                                      0,                                   -I*g,                      0,                                                       0,                                0, -a*(c + 1) - b*d/2 - b*(d + 1)/2 + I*f,                                                      0,                      0,                                0,                                                      0,                              a*c,                                0, 0],
    [                     0,                                      0,                                      0,                                                      0,                                      0,                   -I*g,                                                       0,                                0,                                      0, -a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 - I*(e - f),                    I*g,                                0,                                                      0,                                0,                                0, 0],
    [      -a*c + b*(d + 1),                                      0,                                      0,                                                      0,                                      0,                   -a*c,                                                    -I*g,                                0,                                      0,                                                    I*g, -a*c - a*(c + 1) - b*d,                                0,                                                      0,                                0,                                0, 0],
    [                     0,                              b*(d + 1),                                      0,                                                      0,                                      0,                      0,                                                       0,                             -I*g,                                      0,                                                      0,                      0, -a*c/2 - a*(c + 1)/2 - b*d - I*e,                                                      0,                                0,                                0, 0],
    [                     0,                                      0,                                      0,                                                      0,                                      0,                      0,                                                       0,                                0,                                      0,                                                      0,                      0,                                0, -a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 + I*(e + f),                                0,                                0, 0],
    [                     0,                                      0,                                      0,                                                      0,                                      0,                      0,                                                       0,                                0,                              a*(c + 1),                                                      0,                      0,                                0,                                                      0, -a*c - b*d/2 - b*(d + 1)/2 + I*f,                              I*g, 0],
    [                     0,                                      0,                                      0,                                                      0,                              b*(d + 1),                      0,                                                       0,                                0,                                      0,                                                      0,                      0,                                0,                                                      0,                              I*g, -a*c/2 - a*(c + 1)/2 - b*d + I*e, 0],
    [             a*c + b*d,                                      0,                                      0,                                                      0,                                      0,  a*c + b*d + b*(d + 1),                                                       0,                                0,                                      0,                                                      0,  a*c + a*(c + 1) + b*d,                                0,                                                      0,                                0,                                0, 0]
])

M2 = Matrix([
    [-a*(c + 1) - b*(d + 1),                                      0,                                      0,                                                      0,                                      0,                    a*c,                                                       0,                                0,                                      0,                                                      0,                    b*d,                                0,                                                      0,                                0,                                0],
    [                     0, -a*c/2 - a*(c + 1)/2 - b*(d + 1) - I*e,                                    I*g,                                                      0,                                      0,                      0,                                                       0,                                0,                                      0,                                                      0,                      0,                              b*d,                                                      0,                                0,                                0],
    [                     0,                                    I*g, -a*(c + 1) - b*d/2 - b*(d + 1)/2 - I*f,                                                      0,                                      0,                      0,                                                       0,                              a*c,                                      0,                                                      0,                      0,                                0,                                                      0,                                0,                                0],
    [                     0,                                      0,                                      0, -a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 - I*(e + f),                                      0,                      0,                                                       0,                                0,                                      0,                                                      0,                      0,                                0,                                                      0,                                0,                                0],
    [                     0,                                      0,                                      0,                                                      0, -a*c/2 - a*(c + 1)/2 - b*(d + 1) + I*e,                      0,                                                       0,                                0,                                   -I*g,                                                      0,                      0,                                0,                                                      0,                                0,                              b*d],
    [       a*(c + 1) - b*d,                                      0,                                      0,                                                      0,                                      0, -a*c - b*d - b*(d + 1),                                                     I*g,                                0,                                      0,                                                   -I*g,                   -b*d,                                0,                                                      0,                                0,                                0],
    [                     0,                                      0,                                      0,                                                      0,                                      0,                    I*g, -a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 - I*(-e + f),                                0,                                      0,                                                      0,                   -I*g,                                0,                                                      0,                                0,                                0],
    [                     0,                                      0,                              a*(c + 1),                                                      0,                                      0,                      0,                                                       0, -a*c - b*d/2 - b*(d + 1)/2 - I*f,                                      0,                                                      0,                      0,                             -I*g,                                                      0,                                0,                                0],
    [                     0,                                      0,                                      0,                                                      0,                                   -I*g,                      0,                                                       0,                                0, -a*(c + 1) - b*d/2 - b*(d + 1)/2 + I*f,                                                      0,                      0,                                0,                                                      0,                              a*c,                                0],
    [                     0,                                      0,                                      0,                                                      0,                                      0,                   -I*g,                                                       0,                                0,                                      0, -a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 - I*(e - f),                    I*g,                                0,                                                      0,                                0,                                0],
    [      -a*c + b*(d + 1),                                      0,                                      0,                                                      0,                                      0,                   -a*c,                                                    -I*g,                                0,                                      0,                                                    I*g, -a*c - a*(c + 1) - b*d,                                0,                                                      0,                                0,                                0],
    [                     0,                              b*(d + 1),                                      0,                                                      0,                                      0,                      0,                                                       0,                             -I*g,                                      0,                                                      0,                      0, -a*c/2 - a*(c + 1)/2 - b*d - I*e,                                                      0,                                0,                                0],
    [                     0,                                      0,                                      0,                                                      0,                                      0,                      0,                                                       0,                                0,                                      0,                                                      0,                      0,                                0, -a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 + I*(e + f),                                0,                                0],
    [                     0,                                      0,                                      0,                                                      0,                                      0,                      0,                                                       0,                                0,                              a*(c + 1),                                                      0,                      0,                                0,                                                      0, -a*c - b*d/2 - b*(d + 1)/2 + I*f,                              I*g],
    [                     0,                                      0,                                      0,                                                      0,                              b*(d + 1),                      0,                                                       0,                                0,                                      0,                                                      0,                      0,                                0,                                                      0,                              I*g, -a*c/2 - a*(c + 1)/2 - b*d + I*e]
])

cc1 = M1.connected_components()
cc2 = M2.connected_components()

M1parts = [M1[p,p] for p in cc1]
M2parts = [M2[p,p] for p in cc2]

assert [M.shape for M in M1parts] == [(6, 6), (4, 4), (1, 1), (4, 4), (1, 1)]
assert [M.shape for M in M2parts] == [(5, 5), (4, 4), (1, 1), (4, 4), (1, 1)]
```
They are a 15x15 noninvertible matrix and a 16x16 invertible matrix and the original equation was about computing the inverse. The matrices are moderately sparse and actually have an interesting block structure. The entries in the matrix are polynomials in 7 symbols with coefficients that are involve rational numbers and `I` (i.e. Gaussian rationals or `QQ_I`).

These examples are good for benchmarking for several reasons:

1. They are from a real user's code, so this is something that someone actually wanted to do.
2. Currently Matrix is much too slow to do many operations with these matrices.
3. It is however possible and in fact not too difficult to compute those same operations using DomainMatrix.
4. The examples showcase a range of features that can make things slow.
5. The examples also showcase particular optimisations that can be used.
6. The examples include both an invertible and a non-invertible matrix allowing different operations to be tested (`inv` vs `nullspace` etc).

The examples of things that can be slow are:

1. Dense algorithms being used for sparse matrices.
2. Matrices with symbolic entries being slow in inv, rref etc.
3. The `QQ_I` domain makes certain polynomial operations like gcd, cancel, factor slow.

The optimisations that can be used are:

1. The matrices have block structure revealed by `connected_components` which can reduce operations to smaller matrices.
2. The matrices have polynomial entries that can be handled efficiently by DomainMatrix using fraction-free approaches.
3. We can avoid cancellation over `QQ_I[a,b,c,...]` (or speed up cancellation).
4. Some operations reduce from `QQ_I` to `QQ` which can make things much faster.

The operations that can be computed for these matrices are:

1. Inverse
2. Adjugate
3. Determinant
4. RREF
5. Nullspace
6. LU decomposition, LU solve etc.
7. Charpoly
8. Eigenvalues
9. Eigenvectors
10. Diagonalize

All of these operations can leverage the block structure as well as fraction-free methods (although fraction-free LU solve is not implemented yet).  The operations from inverse through to charpoly can always be computed for any matrix although in some cases we need to avoid divide by zero (which we can if the elements are in a computable domain with zero detection which is the case here with `QQ_I[a,b,c,d,e,f,g]`). For large symbolic matrices the expressions for those operations can blowup though which leads to several challenges:

1. If a relatively simple end result exists then we want to get that result in a predictable and usable form and not a more complicated and predictable but equivalent result.
2. We want to get there in reasonable time without generating enormous intermediate expressions that cannot be simplified easily.
3. With larger expressions it can be very difficult to detect zeros which many algorithms for these operations need to do.

This last point about zero detection is the main problem with symbolic (or exact) linear algebra. The current matrix code is riddled with different ad-hoc approaches for trying to tackle this. The different solvers make different choices and as a result have to compromise between:

1. Speed - some are so slow that they are unusable (for anything remotely like the examples here).
2. Reliability - some solvers will divide by zero expressions or will not detect that a matrix is not invertible. This can lead to invalid expressions for the inverse of non-invertible matrices or just expressions that are invalid even though a matrix is invertible.
3. Simplicity - Avoiding division altogether can result in better solutions for some situations where a matrix is e.g. known to be invertible (a priori). However these techniques might lead to extremely large expressions that cannot be simplified.

A solver that can on the one hand detect a non-invertible matrix and on the other compute a simple expression for an inverse and also do it in reasonable time for arbitrary inputs is impossible n general but DomainMatrix provides a more formalized approach to this that is much better in most typical cases of interest for symbolic linear algebra (there are still cases where some of the other techniques should be preferred though).

Considering the above compromises, DomainMatrix does not compromise in reliability: the result will always be correct and the expressions will be valid (no divide by zero). DomainMatrix uses the poly domains and is a lot faster if the desired end result is in the form of an expanded polynomial (or rational functions). In many cases the expanded polynomial form is the simplest way to represent the output and is probably the only way that we can make the output format predictable. In this sense DomainMatrix also does not compromise on simplicity but there are also cases where the best simplified form does *not* expand everything and those are the cases where DomainMatrix is not suitable. It might be possible to prepare problems where things should not be expanded by translating them into problems where expansion is reasonable e.g. by making a substitution like `(1 + x + y)**100 -> z`. Whether such a substitution exists that does not compromise on correctness is a potentially complicated problem.

Another point about these particular example matrices is that for symbolic matrices larger than 4x4 it is not necessarily possible to compute explicit expressions for the eigenvalues (per Abel-Ruffini theorem). It is not given that eigenvalues, eigenvects, diagonalize etc can be computed at all for arbitrary matrices of this size. To have a hope of being able to compute e.g. eigenvectors with larger symbolic matrices we need to be lucky that there is special structure in both the matrices and the expressions in the matrix. Randomly generated matrices would be unlikely to have such structure but in real user applications special structure is far more common than you might expect. These particular example matrices have such special structure and so we just need to make sure that the matrix code can exploit that.

Here I will show how we can already compute the inverse of the second matrix `M2` although the bits and pieces to do this need to be put together manually for now. Note that I am using a branch that has both gh-25395 and gh-25369 merged in for this demonstration:
```python
In [7]: print(repr(M2))
Matrix([
[-a*(c + 1) - b*(d + 1),                                      0,                                      0,                                                      0,                                      0,                    a*c,                                                       0,                                0,                                      0,                                                      0,                    b*d,                                0,                                                      0,                                0,                                0],
[                     0, -a*c/2 - a*(c + 1)/2 - b*(d + 1) - I*e,                                    I*g,                                                      0,                                      0,                      0,                                                       0,                                0,                                      0,                                                      0,                      0,                              b*d,                                                      0,                                0,                                0],
[                     0,                                    I*g, -a*(c + 1) - b*d/2 - b*(d + 1)/2 - I*f,                                                      0,                                      0,                      0,                                                       0,                              a*c,                                      0,                                                      0,                      0,                                0,                                                      0,                                0,                                0],
[                     0,                                      0,                                      0, -a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 - I*(e + f),                                      0,                      0,                                                       0,                                0,                                      0,                                                      0,                      0,                                0,                                                      0,                                0,                                0],
[                     0,                                      0,                                      0,                                                      0, -a*c/2 - a*(c + 1)/2 - b*(d + 1) + I*e,                      0,                                                       0,                                0,                                   -I*g,                                                      0,                      0,                                0,                                                      0,                                0,                              b*d],
[       a*(c + 1) - b*d,                                      0,                                      0,                                                      0,                                      0, -a*c - b*d - b*(d + 1),                                                     I*g,                                0,                                      0,                                                   -I*g,                   -b*d,                                0,                                                      0,                                0,                                0],
[                     0,                                      0,                                      0,                                                      0,                                      0,                    I*g, -a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 - I*(-e + f),                                0,                                      0,                                                      0,                   -I*g,                                0,                                                      0,                                0,                                0],
[                     0,                                      0,                              a*(c + 1),                                                      0,                                      0,                      0,                                                       0, -a*c - b*d/2 - b*(d + 1)/2 - I*f,                                      0,                                                      0,                      0,                             -I*g,                                                      0,                                0,                                0],
[                     0,                                      0,                                      0,                                                      0,                                   -I*g,                      0,                                                       0,                                0, -a*(c + 1) - b*d/2 - b*(d + 1)/2 + I*f,                                                      0,                      0,                                0,                                                      0,                              a*c,                                0],
[                     0,                                      0,                                      0,                                                      0,                                      0,                   -I*g,                                                       0,                                0,                                      0, -a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 - I*(e - f),                    I*g,                                0,                                                      0,                                0,                                0],
[      -a*c + b*(d + 1),                                      0,                                      0,                                                      0,                                      0,                   -a*c,                                                    -I*g,                                0,                                      0,                                                    I*g, -a*c - a*(c + 1) - b*d,                                0,                                                      0,                                0,                                0],
[                     0,                              b*(d + 1),                                      0,                                                      0,                                      0,                      0,                                                       0,                             -I*g,                                      0,                                                      0,                      0, -a*c/2 - a*(c + 1)/2 - b*d - I*e,                                                      0,                                0,                                0],
[                     0,                                      0,                                      0,                                                      0,                                      0,                      0,                                                       0,                                0,                                      0,                                                      0,                      0,                                0, -a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 + I*(e + f),                                0,                                0],
[                     0,                                      0,                                      0,                                                      0,                                      0,                      0,                                                       0,                                0,                              a*(c + 1),                                                      0,                      0,                                0,                                                      0, -a*c - b*d/2 - b*(d + 1)/2 + I*f,                              I*g],
[                     0,                                      0,                                      0,                                                      0,                              b*(d + 1),                      0,                                                       0,                                0,                                      0,                                                      0,                      0,                                0,                                                      0,                              I*g, -a*c/2 - a*(c + 1)/2 - b*d + I*e]])

In [8]: cc = M2.connected_components()

In [9]: cc
Out[9]: [[0, 5, 6, 10, 9], [1, 2, 7, 11], [3], [4, 8, 13, 14], [12]]
```
What `connected_components` has revealed is that there is a permutation of the rows and columns that can bring the matrix into block diagonal form. In that form we can invert the whole matrix by separately inverting each block:
```python
In [10]: p = sum(cc, [])

In [11]: p
Out[11]: [0, 5, 6, 10, 9, 1, 2, 7, 11, 3, 4, 8, 13, 14, 12]

In [13]: print(repr(M2[p,p]))
Matrix([
[-a*(c + 1) - b*(d + 1),                    a*c,                                                       0,                    b*d,                                                      0,                                      0,                                      0,                                0,                                0,                                                      0,                                      0,                                      0,                                0,                                0,                                                      0],
[       a*(c + 1) - b*d, -a*c - b*d - b*(d + 1),                                                     I*g,                   -b*d,                                                   -I*g,                                      0,                                      0,                                0,                                0,                                                      0,                                      0,                                      0,                                0,                                0,                                                      0],
[                     0,                    I*g, -a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 - I*(-e + f),                   -I*g,                                                      0,                                      0,                                      0,                                0,                                0,                                                      0,                                      0,                                      0,                                0,                                0,                                                      0],
[      -a*c + b*(d + 1),                   -a*c,                                                    -I*g, -a*c - a*(c + 1) - b*d,                                                    I*g,                                      0,                                      0,                                0,                                0,                                                      0,                                      0,                                      0,                                0,                                0,                                                      0],
[                     0,                   -I*g,                                                       0,                    I*g, -a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 - I*(e - f),                                      0,                                      0,                                0,                                0,                                                      0,                                      0,                                      0,                                0,                                0,                                                      0],
[                     0,                      0,                                                       0,                      0,                                                      0, -a*c/2 - a*(c + 1)/2 - b*(d + 1) - I*e,                                    I*g,                                0,                              b*d,                                                      0,                                      0,                                      0,                                0,                                0,                                                      0],
[                     0,                      0,                                                       0,                      0,                                                      0,                                    I*g, -a*(c + 1) - b*d/2 - b*(d + 1)/2 - I*f,                              a*c,                                0,                                                      0,                                      0,                                      0,                                0,                                0,                                                      0],
[                     0,                      0,                                                       0,                      0,                                                      0,                                      0,                              a*(c + 1), -a*c - b*d/2 - b*(d + 1)/2 - I*f,                             -I*g,                                                      0,                                      0,                                      0,                                0,                                0,                                                      0],
[                     0,                      0,                                                       0,                      0,                                                      0,                              b*(d + 1),                                      0,                             -I*g, -a*c/2 - a*(c + 1)/2 - b*d - I*e,                                                      0,                                      0,                                      0,                                0,                                0,                                                      0],
[                     0,                      0,                                                       0,                      0,                                                      0,                                      0,                                      0,                                0,                                0, -a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 - I*(e + f),                                      0,                                      0,                                0,                                0,                                                      0],
[                     0,                      0,                                                       0,                      0,                                                      0,                                      0,                                      0,                                0,                                0,                                                      0, -a*c/2 - a*(c + 1)/2 - b*(d + 1) + I*e,                                   -I*g,                                0,                              b*d,                                                      0],
[                     0,                      0,                                                       0,                      0,                                                      0,                                      0,                                      0,                                0,                                0,                                                      0,                                   -I*g, -a*(c + 1) - b*d/2 - b*(d + 1)/2 + I*f,                              a*c,                                0,                                                      0],
[                     0,                      0,                                                       0,                      0,                                                      0,                                      0,                                      0,                                0,                                0,                                                      0,                                      0,                              a*(c + 1), -a*c - b*d/2 - b*(d + 1)/2 + I*f,                              I*g,                                                      0],
[                     0,                      0,                                                       0,                      0,                                                      0,                                      0,                                      0,                                0,                                0,                                                      0,                              b*(d + 1),                                      0,                              I*g, -a*c/2 - a*(c + 1)/2 - b*d + I*e,                                                      0],
[                     0,                      0,                                                       0,                      0,                                                      0,                                      0,                                      0,                                0,                                0,                                                      0,                                      0,                                      0,                                0,                                0, -a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 + I*(e + f)]])
```
Our task is now to invert the smaller submatrices which we can extract like this:
```python
In [14]: M2blocks = [M2[c,c] for c in cc]

In [15]: for Mi in M2blocks: print(repr(Mi))
Matrix([
[-a*(c + 1) - b*(d + 1),                    a*c,                                                       0,                    b*d,                                                      0],
[       a*(c + 1) - b*d, -a*c - b*d - b*(d + 1),                                                     I*g,                   -b*d,                                                   -I*g],
[                     0,                    I*g, -a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 - I*(-e + f),                   -I*g,                                                      0],
[      -a*c + b*(d + 1),                   -a*c,                                                    -I*g, -a*c - a*(c + 1) - b*d,                                                    I*g],
[                     0,                   -I*g,                                                       0,                    I*g, -a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 - I*(e - f)]])
Matrix([
[-a*c/2 - a*(c + 1)/2 - b*(d + 1) - I*e,                                    I*g,                                0,                              b*d],
[                                   I*g, -a*(c + 1) - b*d/2 - b*(d + 1)/2 - I*f,                              a*c,                                0],
[                                     0,                              a*(c + 1), -a*c - b*d/2 - b*(d + 1)/2 - I*f,                             -I*g],
[                             b*(d + 1),                                      0,                             -I*g, -a*c/2 - a*(c + 1)/2 - b*d - I*e]])
Matrix([[-a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 - I*(e + f)]])
Matrix([
[-a*c/2 - a*(c + 1)/2 - b*(d + 1) + I*e,                                   -I*g,                                0,                              b*d],
[                                  -I*g, -a*(c + 1) - b*d/2 - b*(d + 1)/2 + I*f,                              a*c,                                0],
[                                     0,                              a*(c + 1), -a*c - b*d/2 - b*(d + 1)/2 + I*f,                              I*g],
[                             b*(d + 1),                                      0,                              I*g, -a*c/2 - a*(c + 1)/2 - b*d + I*e]])
Matrix([[-a*c/2 - a*(c + 1)/2 - b*d/2 - b*(d + 1)/2 + I*(e + f)]])
```
We have now reduced our original problem on a 16x16 matrices to 5 smaller problems with two matrices being 1x1 that are trivial, then two 4x4 matrices and lastly one 5x5 submatrix which will be the hardest part.

We can invert each matrix separately using `inv_den` to obtain an inverse and denominator. This is a potentially slow part:
```python
In [19]: for M2b in M2blocks:
    ...:     %time inv, den = M2b.to_DM().inv_den()
    ...:     M2inv_blocks.append(inv.to_Matrix() / den.as_expr())
    ...:
CPU times: user 1.19 s, sys: 0 ns, total: 1.19 s
Wall time: 1.19 s
CPU times: user 251 ms, sys: 0 ns, total: 251 ms
Wall time: 251 ms
CPU times: user 4.87 ms, sys: 0 ns, total: 4.87 ms
Wall time: 4.87 ms
CPU times: user 256 ms, sys: 0 ns, total: 256 ms
Wall time: 257 ms
CPU times: user 3.23 ms, sys: 0 ns, total: 3.23 ms
Wall time: 3.24 ms
```
The slowest result was for the larger 5x5 matrix which took around 1 second. There are ways to make this faster e.g. in this case `adj_det` is faster and gives the same result. Also `python_flint` can be used to make the elementary polynomial arithmetic much faster (a poly over `QQ_I` could be represented as a pair of flint's multivariate polys `p1(a,b,c,d,e,f,g) + I*p2(a,b,c,d,e,f,g)`).

Note here I converted the inverse back to Matrix before dividing which prevents any attempt at polynomial cancellation that we would otherwise get from dividing in DomainMatrix form. This means we don't have a fully cancelled result but the form will be a ratio of polynomials. I did this in this example because polynomial gcd is slow over `ZZ_I/QQ_I`. We can speed up gcd for extension fields but we should still provide users options for controlling cancellation since it is a post-simplification step that is potentially slow and sometimes not needed but in some cases is important for obtaining a simplified result.

These inverse blocks represent the inverses of the blocks in the permuted form of the matrix. We can see what e.g. the first 5x5 inverse looks like. I will only show the upper-left entry because the expressions are large:
```python
In [43]: print(repr(M2inv_blocks[0][0,0]))
(-2*a**4*c**4 - 3*a**4*c**3 - 3*a**4*c**2/2 - a**4*c/4 - 8*a**3*b*c**3*d - 4*a**3*b*c**3 - 10*a**3*b*c**2*d - 5*a**3*b*c**2 - 4*a**3*b*c*d - 2*a**3*b*c - a**3*b*d/2 - a**3*b/4 - 12*a**2*b**2*c**2*d**2 - 11*a**2*b**2*c**2*d - 5*a**2*b**2*c**2/2 - 11*a**2*b**2*c*d**2 - 10*a**2*b**2*c*d - 9*a**2*b**2*c/4 - 5*a**2*b**2*d**2/2 - 9*a**2*b**2*d/4 - a**2*b**2/2 - 2*a**2*c**2*e**2 + 4*a**2*c**2*e*f - 2*a**2*c**2*f**2 - 8*a**2*c**2*g**2 - a**2*c*e**2 + 2*a**2*c*e*f - a**2*c*f**2 - 6*a**2*c*g**2 - a**2*g**2 - 8*a*b**3*c*d**3 - 10*a*b**3*c*d**2 - 4*a*b**3*c*d - a*b**3*c/2 - 4*a*b**3*d**3 - 5*a*b**3*d**2 - 2*a*b**3*d - a*b**3/4 - 4*a*b*c*d*e**2 + 8*a*b*c*d*e*f - 4*a*b*c*d*f**2 - 16*a*b*c*d*g**2 - 2*a*b*c*e**2 + 4*a*b*c*e*f - 2*a*b*c*f**2 - 6*a*b*c*g**2 - 2*a*b*d*e**2 + 4*a*b*d*e*f - 2*a*b*d*f**2 - 6*a*b*d*g**2 - a*b*e**2 + 2*a*b*e*f - a*b*f**2 - 2*a*b*g**2 - 2*b**4*d**4 - 3*b**4*d**3 - 3*b**4*d**2/2 - b**4*d/4 - 2*b**2*d**2*e**2 + 4*b**2*d**2*e*f - 2*b**2*d**2*f**2 - 8*b**2*d**2*g**2 - b**2*d*e**2 + 2*b**2*d*e*f - b**2*d*f**2 - 6*b**2*d*g**2 - b**2*g**2)/(8*a**4*b*c**4*d + 4*a**4*b*c**4 + 16*a**4*b*c**3*d + 8*a**4*b*c**3 + 12*a**4*b*c**2*d + 6*a**4*b*c**2 + 4*a**4*b*c*d + 2*a**4*b*c + a**4*b*d/2 + a**4*b/4 + 24*a**3*b**2*c**3*d**2 + 24*a**3*b**2*c**3*d + 6*a**3*b**2*c**3 + 36*a**3*b**2*c**2*d**2 + 36*a**3*b**2*c**2*d + 9*a**3*b**2*c**2 + 18*a**3*b**2*c*d**2 + 18*a**3*b**2*c*d + 9*a**3*b**2*c/2 + 3*a**3*b**2*d**2 + 3*a**3*b**2*d + 3*a**3*b**2/4 + 8*a**3*c**3*g**2 + 12*a**3*c**2*g**2 + 6*a**3*c*g**2 + a**3*g**2 + 24*a**2*b**3*c**2*d**3 + 36*a**2*b**3*c**2*d**2 + 18*a**2*b**3*c**2*d + 3*a**2*b**3*c**2 + 24*a**2*b**3*c*d**3 + 36*a**2*b**3*c*d**2 + 18*a**2*b**3*c*d + 3*a**2*b**3*c + 6*a**2*b**3*d**3 + 9*a**2*b**3*d**2 + 9*a**2*b**3*d/2 + 3*a**2*b**3/4 + 8*a**2*b*c**2*d*e**2 - 16*a**2*b*c**2*d*e*f + 8*a**2*b*c**2*d*f**2 + 24*a**2*b*c**2*d*g**2 + 4*a**2*b*c**2*e**2 - 8*a**2*b*c**2*e*f + 4*a**2*b*c**2*f**2 + 12*a**2*b*c**2*g**2 + 8*a**2*b*c*d*e**2 - 16*a**2*b*c*d*e*f + 8*a**2*b*c*d*f**2 + 24*a**2*b*c*d*g**2 + 4*a**2*b*c*e**2 - 8*a**2*b*c*e*f + 4*a**2*b*c*f**2 + 12*a**2*b*c*g**2 + 2*a**2*b*d*e**2 - 4*a**2*b*d*e*f + 2*a**2*b*d*f**2 + 6*a**2*b*d*g**2 + a**2*b*e**2 - 2*a**2*b*e*f + a**2*b*f**2 + 3*a**2*b*g**2 + 8*a*b**4*c*d**4 + 16*a*b**4*c*d**3 + 12*a*b**4*c*d**2 + 4*a*b**4*c*d + a*b**4*c/2 + 4*a*b**4*d**4 + 8*a*b**4*d**3 + 6*a*b**4*d**2 + 2*a*b**4*d + a*b**4/4 + 8*a*b**2*c*d**2*e**2 - 16*a*b**2*c*d**2*e*f + 8*a*b**2*c*d**2*f**2 + 24*a*b**2*c*d**2*g**2 + 8*a*b**2*c*d*e**2 - 16*a*b**2*c*d*e*f + 8*a*b**2*c*d*f**2 + 24*a*b**2*c*d*g**2 + 2*a*b**2*c*e**2 - 4*a*b**2*c*e*f + 2*a*b**2*c*f**2 + 6*a*b**2*c*g**2 + 4*a*b**2*d**2*e**2 - 8*a*b**2*d**2*e*f + 4*a*b**2*d**2*f**2 + 12*a*b**2*d**2*g**2 + 4*a*b**2*d*e**2 - 8*a*b**2*d*e*f + 4*a*b**2*d*f**2 + 12*a*b**2*d*g**2 + a*b**2*e**2 - 2*a*b**2*e*f + a*b**2*f**2 + 3*a*b**2*g**2 + 8*b**3*d**3*g**2 + 12*b**3*d**2*g**2 + 6*b**3*d*g**2 + b**3*g**2)

In [44]: print(repr(numer(M2inv_blocks[0][0,0])))
-2*a**4*c**4 - 3*a**4*c**3 - 3*a**4*c**2/2 - a**4*c/4 - 8*a**3*b*c**3*d - 4*a**3*b*c**3 - 10*a**3*b*c**2*d - 5*a**3*b*c**2 - 4*a**3*b*c*d - 2*a**3*b*c - a**3*b*d/2 - a**3*b/4 - 12*a**2*b**2*c**2*d**2 - 11*a**2*b**2*c**2*d - 5*a**2*b**2*c**2/2 - 11*a**2*b**2*c*d**2 - 10*a**2*b**2*c*d - 9*a**2*b**2*c/4 - 5*a**2*b**2*d**2/2 - 9*a**2*b**2*d/4 - a**2*b**2/2 - 2*a**2*c**2*e**2 + 4*a**2*c**2*e*f - 2*a**2*c**2*f**2 - 8*a**2*c**2*g**2 - a**2*c*e**2 + 2*a**2*c*e*f - a**2*c*f**2 - 6*a**2*c*g**2 - a**2*g**2 - 8*a*b**3*c*d**3 - 10*a*b**3*c*d**2 - 4*a*b**3*c*d - a*b**3*c/2 - 4*a*b**3*d**3 - 5*a*b**3*d**2 - 2*a*b**3*d - a*b**3/4 - 4*a*b*c*d*e**2 + 8*a*b*c*d*e*f - 4*a*b*c*d*f**2 - 16*a*b*c*d*g**2 - 2*a*b*c*e**2 + 4*a*b*c*e*f - 2*a*b*c*f**2 - 6*a*b*c*g**2 - 2*a*b*d*e**2 + 4*a*b*d*e*f - 2*a*b*d*f**2 - 6*a*b*d*g**2 - a*b*e**2 + 2*a*b*e*f - a*b*f**2 - 2*a*b*g**2 - 2*b**4*d**4 - 3*b**4*d**3 - 3*b**4*d**2/2 - b**4*d/4 - 2*b**2*d**2*e**2 + 4*b**2*d**2*e*f - 2*b**2*d**2*f**2 - 8*b**2*d**2*g**2 - b**2*d*e**2 + 2*b**2*d*e*f - b**2*d*f**2 - 6*b**2*d*g**2 - b**2*g**2
```
Note that the result would but simpler if we had *not* divided by the denominator and kept the denominator separate. Users expect the output of `Matrix.inv()` to return the result as a single matrix with the denominator dividing every entry though so we go with that here. Also having computed the inverse blocks separately we cannot recombine them into one matrix unless we either rescale them all to have the same divisor or divide each block's divisor in.

We can now recombine these block inverses to make a full inverse for the whole matrix:
```python
In [23]: for c, b in zip(cc, M2inv_blocks):
    ...:     M2inv[c,c] = b
    ...:
---------------------------------------------------------------------------
IndexError
```
Turns out you can't insert into a matrix using fancy indexing like that. I guess we need some Matrix method for that:
```python
In [24]: for c, b in zip(cc, M2inv_blocks):
    ...:     for i in range(len(c)):
    ...:         for j in range(len(c)):
    ...:             M2inv[c[i],c[j]] = b[i,j]
    ...:
```
This is now the inverse. We can check by multiplying the original matrix but when using Matrix (rather than `DomainMatrix`) that multiplication would not give a simplified result. Instead I will convert the result to DomainMatrix and back to simplify it:
```python
In [40]: a, b, c, d, e, f, g = symbols('a, b, c, d, e, f, g')

In [41]: %time (M2inv * M2).to_DM(QQ.frac_field(a,b,c,d,e,f,g,I)).to_Matrix()
CPU times: user 30.1 s, sys: 0 ns, total: 30.1 s
Wall time: 30.1 s
Out[41]:
⎡1  0  0  0  0  0  0  0  0  0  0  0  0  0  0⎤
⎢                                           ⎥
⎢0  1  0  0  0  0  0  0  0  0  0  0  0  0  0⎥
⎢                                           ⎥
⎢0  0  1  0  0  0  0  0  0  0  0  0  0  0  0⎥
⎢                                           ⎥
⎢0  0  0  1  0  0  0  0  0  0  0  0  0  0  0⎥
⎢                                           ⎥
⎢0  0  0  0  1  0  0  0  0  0  0  0  0  0  0⎥
⎢                                           ⎥
⎢0  0  0  0  0  1  0  0  0  0  0  0  0  0  0⎥
⎢                                           ⎥
⎢0  0  0  0  0  0  1  0  0  0  0  0  0  0  0⎥
⎢                                           ⎥
⎢0  0  0  0  0  0  0  1  0  0  0  0  0  0  0⎥
⎢                                           ⎥
⎢0  0  0  0  0  0  0  0  1  0  0  0  0  0  0⎥
⎢                                           ⎥
⎢0  0  0  0  0  0  0  0  0  1  0  0  0  0  0⎥
⎢                                           ⎥
⎢0  0  0  0  0  0  0  0  0  0  1  0  0  0  0⎥
⎢                                           ⎥
⎢0  0  0  0  0  0  0  0  0  0  0  1  0  0  0⎥
⎢                                           ⎥
⎢0  0  0  0  0  0  0  0  0  0  0  0  1  0  0⎥
⎢                                           ⎥
⎢0  0  0  0  0  0  0  0  0  0  0  0  0  1  0⎥
⎢                                           ⎥
⎣0  0  0  0  0  0  0  0  0  0  0  0  0  0  1⎦
```
The time there is all taken computing polynomial gcds while converting into DomainMatrix. I made the domain `QQ.frac_field(a,b,c,d,e,f,g,I)` treating `I` as a symbol to avoid gcd with `QQ_I`. A better approach would have been if we could have kept the denominator `d` separate because then the above would be much faster and we would just get `d*eye(15)` as the output.

Other calculations with `M1` and `M2` can be similar to this: use the block structure, use fraction-free or division free algorithms, recombine and convert back to matrix. It should be made possible to compute all the operations I listed above for both of these two matrices.
