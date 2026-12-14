# 20351: bug? of eigenvects

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20351](https://github.com/sympy/sympy/issues/20351) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2020-10-29 |
| **Updated** | 2020-12-15 |

## Body

Hi, thanks for development.
The following eigenvects runs correctly except the version 1.6.1.
What is wrong?

``` python
from sympy import *
init_printing()
M = Matrix([[0, 1, 1, 1, 1, 0, 1],
[1, 0, 0, 0, 0, 0, 0],
[1, 1, 0, 0, 0, 0, 0],
[0, 1, 1, 0, 1, 0, 0],
[1, 0, 1, 1, 0, 1, 0],
[1, 0, 0, 0, 1, 0, 0],
[0, 0, 0, 0, 1, 0, 0]])
Mt = M.T
V = [1/5,1,1/2,1/3,1/4,1/2,1]
#V = [Rational(1,5),1,Rational(1,2),Rational(1,3),Rational(1,4),Rational(1,2),1]
VA = diag(*V)
trans_mat = Mt*VA
# trans_mat.eigenvects(error_when_incomplete=False)
trans_mat.eigenvects()
```

The eigenvector with eigenvalue of '1.0+0.0i' shows real numbers.
But the above code gave conjugate numbers.
