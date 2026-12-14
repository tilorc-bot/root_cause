# 22238: Sympy BlockMatrix inversion yields wrong signs for entries beyond a certain BlockMatrix size

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22238](https://github.com/sympy/sympy/issues/22238) |
| **State** | open |
| **Labels** | `matrices`, `matrices.expressions` |
| **Opened** | 2021-10-08 |
| **Updated** | 2021-10-09 |

## Body

In my recent project, I noticed that symbolic BlockMatrix inversion in SymPy seems to yield wrong signs for triangular BlockMatrices past a certain number of blocks. For 2-by-2 and 3-by-3 block matrices, everything is fine, but for 4-by-4 block matrices (and beyond) some matrix entries have the wrong sign. This can be verified by recognizing that due to the recursive nature of Block matrix inversion (https://en.wikipedia.org/wiki/Block_matrix#Block_matrix_inversion) the upper-left entries of inverted block matrices should always be the same, irrespective of how many blocks the matrix has. And yet, past size 4-by-4, at least the entry in the second row, first column has the wrong sign ('+' instead of '-'). 

I have attached an example below:

```
import sympy as sym

C11 = sym.MatrixSymbol('C11',1,1)

C21 = sym.MatrixSymbol('C21',1,1)
C22 = sym.MatrixSymbol('C22',1,1)

C31 = sym.MatrixSymbol('C31',1,1)
C32 = sym.MatrixSymbol('C32',1,1)
C33 = sym.MatrixSymbol('C33',1,1)

C41 = sym.MatrixSymbol('C41',1,1)
C42 = sym.MatrixSymbol('C42',1,1)
C43 = sym.MatrixSymbol('C43',1,1)
C44 = sym.MatrixSymbol('C44',1,1)

C51 = sym.MatrixSymbol('C51',1,1)
C52 = sym.MatrixSymbol('C52',1,1)
C53 = sym.MatrixSymbol('C53',1,1)
C54 = sym.MatrixSymbol('C54',1,1)
C55 = sym.MatrixSymbol('C55',1,1)

Z   = sym.ZeroMatrix(1,1)

# Create blockmatrices of different size and invert them
# The upper left block matrix entries should always be the same

# -----------------------------------------------------------------------------

# Try a 2-by-2 block matrix
C   = sym.BlockMatrix([
    [C11,   Z],
    [C21,   C22]])

print('2-by-2 block matrix inversion: (signs still correct)')
Cinv    = C.inverse()
Cinv    = sym.block_collapse(Cinv).expand().simplify()

print(Cinv)

# -----------------------------------------------------------------------------

# Try a 3-by-3 block matrix
C   = sym.BlockMatrix([
    [C11,   Z,    Z],
    [C21,   C22,  Z],
    [C31,   C32,  C33]])

print('3-by-3 block matrix inversion: (signs still correct)')
Cinv    = C.inverse()
Cinv    = sym.block_collapse(Cinv).expand().simplify()

print(Cinv)

# -----------------------------------------------------------------------------

# Try a 4-by-4 block matrix
C   = sym.BlockMatrix([
    [C11,   Z,    Z,    Z],
    [C21,   C22,  Z,    Z],
    [C31,   C32,  C33,  Z],
    [C41,   C42,  C43,  C44]])

print('4-by-4 block matrix inversion: (signs wrong, see block [1,0])')
Cinv    = C.inverse()
Cinv    = sym.block_collapse(Cinv).expand().simplify()

print(Cinv)

# -----------------------------------------------------------------------------

# Try a 5-by-5 block matrix
C   = sym.BlockMatrix([
    [C11,   Z,    Z,    Z,    Z],
    [C21,   C22,  Z,    Z,    Z],
    [C31,   C32,  C33,  Z,    Z],
    [C41,   C42,  C43,  C44,  Z],
    [C51,   C52,  C53,  C54,  C55]])

print('5-by-5 block matrix inversion: (issue persists)')
Cinv    = C.inverse()
Cinv    = sym.block_collapse(Cinv).expand().simplify()

print(Cinv)
```
