# 29139: smith_normal_decomp returns non-unimodular V matrix (det(V) ≠ ±1)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29139](https://github.com/sympy/sympy/issues/29139) |
| **State** | open |
| **Labels** | `domainmatrix`, `matrices` |
| **Opened** | 2026-02-11 |
| **Updated** | 2026-02-11 |

## Body

I am computing the Smith Normal Form of an integer matrix using `smith_normal_decomp`. According to the definition over ℤ, the decomposition shoudl return V,W,D such that V and D are orthogonal with |det| = 1. 
However, for some matrices the returned matrix V has determinant far from ±1.

Is this expected behavior? Or a bug?

This is the matrix (16x16) that fails:
`J = Matrix([
[ 16,  24,   8,  16,   8,  16, 0,  0, -16,  0,   0,  0, 16, 16, 0, 0],
[  0,   0,   0,   0,   8,   0, 0,  0,   0,  0,   0,  0,  0,  0, 0, 0],
[  8,   8,   0,   0,   0,   0, 0,  0,   0,  0,   0,  0,  0,  0, 0, 0],
[  0,   0,   0,   0,   8,   0, 0,  0,   0,  0,  16,  0,  0,  0, 0, 0],
[ -8,  -8,   8,  16,   8,   0, 0,  0,  16, 16,   0,  0,  0,  0, 0, 0],
[  4,  -8,   0,   0, -16,   0, 0,  0,   8,  0,  -8,  8, -8, -8, 0, 0],
[  4,   0,  -4,  -8,  -8,   0, 0,  0,  -8, -8,   0,  0,  0,  0, 0, 0],
[-12, -16,  -4,  -8, -12,   0, 8, -8,   8,  0,  -8,  0, -8, -8, 0, 0],
[ -4,  -8,   0,  -4, -12,   0, 0,  0,   0,  0,  -8,  0, -8,  0, 0, 0],
[  8,   8,   4,  -8,  -8,   0, 0,  8,  -8, -8,  -8,  0,  0,  0, 0, 0],
[-12, -12, -12, -16, -12,  -8, 0, -8,   0, -8,   0,  0, -8, -8, 0, 0],
[-12, -16,  -4,  -4,  -8,  -8, 0,  0,   8,  0,  -8,  0, -8, -8, 0, 0],
[  4,   8,   0,  -4,  -8,   0, 0,  0,  -8, -8,  -8,  0,  0,  8, 0, 0],
[ -8,  -8,  -4, -12, -16,  -8, 0,  0,   8, -8,  -8,  0, -8, -8, 0, 0],
[-16, -16,  -8, -24,   4, -16, 0,  0,   0, -8,   0, -8, -8, -8, 8, 0],
[  8,  -8, -12,  -4, -12,   0, 0,  0,  -8, -8, -16,  8,  0, -8, 0, 8]])
`

A code that demonstrates the problem:
` D, V, W = smith_normal_decomp(J, domain=ZZ)`
`assert abs(np.linalg.det(V)) == 1`

Thanks!
