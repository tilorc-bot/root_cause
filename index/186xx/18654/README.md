# 18654: matrix slice does not act as block view (different wrt numpy)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18654](https://github.com/sympy/sympy/issues/18654) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2020-02-14 |
| **Updated** | 2020-02-15 |

## Body

Hi, I looked a bit at related bugs but this seems different.
```python
import numpy as np
import sympy as sp

bbr = (slice(2,5), slice(2,5)) # Block at the Bottom Right

spI = sp.eye(4)
npI = np.identity(4)

npI[bbr][0,0] = 88 # this sets element [2,2]
print(npI)

spI[bbr][0,0] = 88
sp.pprint(spI)   # no 88 was written in the original matrix
```

Output:
```
[[ 1.  0.  0.  0.]
 [ 0.  1.  0.  0.]
 [ 0.  0. 88.  0.]
 [ 0.  0.  0.  1.]]
⎡1  0  0  0⎤
⎢          ⎥
⎢0  1  0  0⎥
⎢          ⎥
⎢0  0  1  0⎥
⎢          ⎥
⎣0  0  0  1⎦
```

The slice of the matrix does not behave as the NumPy counterpart.
Is it intended?
