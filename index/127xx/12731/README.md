# 12731: Lambdify and Matrix  : considerable slowdown for large sizes 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12731](https://github.com/sympy/sympy/issues/12731) |
| **State** | open |
| **Labels** | `Performance`, `matrices`, `utilities.lambdify` |
| **Opened** | 2017-06-10 |
| **Updated** | 2019-03-07 |

## Body

I recently updated to 1.0.1dev and noticed that parts of my code ran much, much slower, for some configurations seemingly endless. (Ran fine with sympy 1.0).

Trying to pin down the problem, it seems that using `lambdify` on larger matrices is surprisingly slow in 1.0.1:

```
import sympy
from time import time
X = sympy.DeferredVector("X")

for size in [30,50,100,150,300]:
    tic = time()
    A = np.random.random((size,size+1))
    expr = sympy.Matrix(A*X[0])
    lamb = sympy.lambdify(X,expr,modules="numpy")
    print(str(size) + ": " + str(time()-tic))
``` 
My timings were
``` 
30 - 1s
50 - 5s
100 - 150s
150 - 1050s
300 - (cancelled after 2h)
``` 

Interestingly, the problem does not seem to appear when using `SparseMatrix` even when the matrix in question is completely dense:
```
for size in [30,50,100,150,300]:
    tic = time()
    A = np.random.random((size,size+1))
    expr = sympy.SparseMatrix(A*X[0])
    lamb = sympy.lambdify(X,expr,modules="numpy")
    print(str(size) + ": " + str(time()-tic))

30: 1.1394383907318115
50: 2.732539176940918
100: 10.342264652252197
150: 22.770662546157837
300: 91.08614039421082
```
(Here, time is roughly quadratic in size, as I would expect.)
