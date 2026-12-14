# 19401: Unable to compute eigenvalues of 6x6 float matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19401](https://github.com/sympy/sympy/issues/19401) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2020-05-22 |
| **Updated** | 2020-05-23 |

## Body

From SO:
https://stackoverflow.com/questions/61964501/compute-the-real-jordan-normal-canonical-form-of-a-6-by-6-matrix-in-python-sy

```python
M = Matrix([
[ -0.7926146, 2.05912289, 1.71702403,  -1.4386375, -0.49755248,   0.2419388],
[-1.26814802, 2.60424216, 1.04546443, -0.96713916,  0.08691549, -0.09850798],
[        1.0,        0.0,        0.0,         0.0,         0.0,         0.0],
[        0.0,        1.0,        0.0,         0.0,         0.0,         0.0],
[        0.0,        0.0,        1.0,         0.0,         0.0,         0.0],
[        0.0,        0.0,        0.0,         1.0,         0.0,         0.0]])
```
This gives
```julia
In [5]: M.eigenvals()                                                                                                             
---------------------------------------------------------------------------
MatrixError                               Traceback (most recent call last)
<ipython-input-5-1b9fc5a97195> in <module>
----> 1 M.eigenvals()

~/current/sympy/sympy/sympy/matrices/matrices.py in eigenvals(self, error_when_incomplete, **flags)
   1282         if error_when_incomplete and (sum(eigs.values()) if
   1283             isinstance(eigs, dict) else len(eigs)) != self.cols:
-> 1284             raise MatrixError("Could not compute eigenvalues for {}".format(self))
   1285 
   1286         # Since 'simplify' flag is unsupported in roots()

MatrixError: Could not compute eigenvalues for Matrix([[-0.792614600000000, 2.05912289000000, 1.71702403000000, -1.43863750000000, -0.497552480000000, 0.241938800000000], [-1.26814802000000, 2.60424216000000, 1.04546443000000, -0.967139160000000, 0.0869154900000000, -0.0985079800000000], [1.00000000000000, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 1.00000000000000, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 1.00000000000000, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 1.00000000000000, 0.0, 0.0]])
```
