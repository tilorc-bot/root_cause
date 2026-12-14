# 16233: troubles with comparisons involving MinimalMatrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16233](https://github.com/sympy/sympy/issues/16233) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2019-03-11 |
| **Updated** | 2019-03-11 |

## Body

In master when I try to compare a SpecialOnlyMatrix with a Matrix
(using some new initialization parameters that are interpreted
by the SpecialOnlyMatrix), I get an error when trying the 
comparison one way but not the other:
```python
>>> from sympy.matrices.tests.test_commonmatrix import *
>>> s=SpecialOnlyMatrix.diag({-1: 1}, {}, 2)
>>> m=diag({-1: 1}, {}, 2)
>>> s==m
True
>>> m==s
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "sympy\matrices\dense.py", line 46, in __eq__
    other = sympify(other)
  File "sympy\core\sympify.py", line 344, in sympify
    rational=rational) for x in a])
  File "sympy\matrices\common.py", line 2418, in __init__
    raise NotImplementedError("Cannot initialize matrix with given parameters")
NotImplementedError: Cannot initialize matrix with given parameters
```
If I apply this diff I don't get the error but they don't compare the same
(and I think that is because the _MinimalMatrix is not recognized in sympy_classes)
```
diff --git a/sympy/matrices/common.py b/sympy/matrices/common.py
index 390966d..ef3307f 100644
--- a/sympy/matrices/common.py
+++ b/sympy/matrices/common.py
@@ -2402,20 +2402,22 @@ def __init__(self, rows, cols=None, mat=None):
             mat = list(mat(i, j) for i in range(rows) for j in range(cols))
         if cols is None and mat is None:
             mat = rows
-        rows, cols = getattr(mat, 'shape', (rows, cols))
-        try:
-            # if we passed in a list of lists, flatten it and set the size
-            if cols is None and mat is None:
-                mat = rows
-            cols = len(mat[0])
-            rows = len(mat)
-            mat = [x for l in mat for x in l]
-        except (IndexError, TypeError):
-            pass
+            if not type(mat) in (list, tuple):
+                rows, cols = getattr(mat, 'shape', (None, None))
+            else:
+                if not mat:
+                    rows = cols = 0
+                elif type(mat[0]) in (list, tuple):
+                    # if we passed in a list of lists, flatten it and set the size
+                    rows = len(mat)
+                    mat = [x for l in mat for x in l]
+                    try:
+                        # all cols should have been the same length
+                        cols = as_int(len(mat)/rows, strict=False)
+                    except ValueError:
+                        rows = cols = None
         self.mat = tuple(self._sympify(x) for x in mat)
         self.rows, self.cols = rows, cols
-        if self.rows is None or self.cols is None:
-            raise NotImplementedError("Cannot initialize matrix with given parameters")
 
     def __getitem__(self, key):
         def _normalize_slices(row_slice, col_slice):
```
```python
>>> from sympy.matrices.tests.test_commonmatrix import *
>>> s=SpecialOnlyMatrix.diag({-1: 1}, {}, 2)
>>> m=diag({-1: 1}, {}, 2)
>>> m==s,s==m
(False, True)
```
Perhaps the issue is that these special classes are not supposed to be directly called themselves (as they are in the unit tests) so then this doesn't arise in the usual operations. If so this can be closed as WontFix
