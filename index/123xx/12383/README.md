# 12383: `flatten` returns wrong result for lists of Arrays

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12383](https://github.com/sympy/sympy/issues/12383) |
| **State** | open |
| **Labels** | `utilities` |
| **Opened** | 2017-03-21 |
| **Updated** | 2019-03-11 |

## Body

When using `flatten` on a list of `Array` objects, the flattened list, the result is as if one had called 
`flatten([ Array1, Array1.shape, Array2, Array2.shape, ...])`. 

Example code:

```
from sympy import pprint, flatten, Matrix
from sympy.tensor.array import Array 
pprint(flatten( [ Matrix([[0,0],[0,0]]), Matrix([[0,0],[0,0]]) ] ))
pprint(flatten( [ Array ([[0,0],[0,0]]), Array ([[0,0],[0,0]]) ] ))
```

Expected output:
```
[0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0]
```

Obtained output:
```
[0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 2, 2]
```

Using sympy (1.0) on Windows 10 through the Anaconda distribution.
