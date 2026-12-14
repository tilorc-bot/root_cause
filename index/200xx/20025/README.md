# 20025: Implement canonicalization algorithm of matrix trace with cyclic or dihedral permutations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20025](https://github.com/sympy/sympy/issues/20025) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2020-08-31 |
| **Updated** | 2021-12-12 |

## Body

There are some properties of matrix trace that can be used to
https://en.wikipedia.org/wiki/Trace_(linear_algebra)#Cyclic_property

Currently, sympy is not able to canonicalize matrix trace with cyclic permutation.
But of course, since it only allows cyclic permutations, this can be tricky to decide which form would be the canonical form of `Trace` with matrix multiplication, but this can be done as how combinatorics module canonicalizes cyclic permutations with an addition of lexicographical order.

```python3
from sympy import *

m1, m2, m3 = symbols('m1 m2 m3', integer=True)
A = MatrixSymbol('A', m1, m2)
B = MatrixSymbol('B', m2, m1)

trace(A*B)
trace(B*A).doit()
```

It's not difficult to figure out that matrix trace is invariant under any cyclic permutations, by the following inductive principles
![image](https://user-images.githubusercontent.com/34944973/91743389-b173f100-ebf2-11ea-91d7-b11de2023f05.png)

But I had found some other clues that the matrix multiplication can be identified with the dihedral group if all the matrices are symmetric
https://math.stackexchange.com/questions/2468801/trace-permutation-of-product-of-symmetric-matrices/2468837
http://users.bestweb.net/~quenell/pubpdf/trace.pdf

However, I don't know if there are some more deeper theorem than this.
