# 10266: Autowrap produces incorrect code for implied summation of indexed expressions in exponent

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10266](https://github.com/sympy/sympy/issues/10266) |
| **State** | open |
| **Labels** | `tensor`, `utilities.autowrap` |
| **Opened** | 2015-12-16 |
| **Updated** | 2015-12-20 |

## Body

Here's an example:

```
import sympy as sy
from sympy.tensor import IndexedBase, Idx
from sympy.utilities.autowrap import autowrap

B = IndexedBase('B')
X = IndexedBase('X')
dim1 = sy.symbols('dim1', integer=True)
k = Idx('k',range=dim1)

eBX = sy.exp(B[k]*X[k])
f_eBX = autowrap(eBX)

f_eBX([1,1,1],[1,1,1],3)
>>> 1.0
```

The generated Fortran code is:

```
REAL*8 function autofunc(B, X, dim1)
implicit none
INTEGER*4, intent(in) :: dim1
REAL*8, intent(in), dimension(1:dim1) :: B
REAL*8, intent(in), dimension(1:dim1) :: X
INTEGER*4 :: k

autofunc = exp(B(k)*X(k))

end function
```

The problem seems to be that the implied summation is not carried out. For comparison, the same code without the exponent produces the correct output:

```
BX = B[k]*X[k]
f_BX = autowrap(BX)

f_BX([1,1,1],[1,1,1],3)
>>> 3.0
```

The generated Fortran code is:

```
REAL*8 function autofunc(B, X, dim1)
implicit none
INTEGER*4, intent(in) :: dim1
REAL*8, intent(in), dimension(1:dim1) :: B
REAL*8, intent(in), dimension(1:dim1) :: X
INTEGER*4 :: k

autofunc = 0
do k = 1, dim1
   autofunc = autofunc + B(k)*X(k)
end do

end function
```

