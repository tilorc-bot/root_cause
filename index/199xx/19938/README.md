# 19938: Introducing domain objects for matrix ring

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19938](https://github.com/sympy/sympy/issues/19938) |
| **State** | open |
| **Labels** | `matrices`, `polys` |
| **Opened** | 2020-08-10 |
| **Updated** | 2025-03-03 |

## Body

There are two categories I think that th
- Matrix ring : square matrix with fixed shape
- Matrix ringoid : rectangular matrix with arbitrary shape
  The reason it's rather called *ringoid* is that ring requires arithmetics to be defined across every elements while not every matrix can be multiplied if they don't have compatible shape
  https://edwardburkard.com/Talks/Ringoid%20Presentation.pdf

So the primary definition would be
- MatrixRing(S.Integers, 2) : 2*2 square matrix with integers
- MatrixRingoid(S.Integers) : Any matrix with integers

One clear advantage I'd find for defining matrix ring is that that it can be used for building block matrix of DomainMatrix
- MatrixRing(MatrixRing(...)) : for square block matrix composed of square blocks
- MatrixRingoid(MatrixRing(...)) : for rectangular block matrix composed of square blocks
- MatrixRingoid(MatrixRingoid(...)) : for rectangular block matrix composed of rectangular blocks

And the other advantage is that we can delegate special matrix constructors like `ones`, `zeros`, `eye` to `MatrixRing` or `MatrixRingoid` than `DomainMatrix`.

