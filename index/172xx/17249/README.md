# 17249: Immutable matrix performance

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17249](https://github.com/sympy/sympy/issues/17249) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2019-07-24 |
| **Updated** | 2019-07-24 |

## Body

I see immutable matrices takes about 150% time compared with mutable matrices for accessing elements.
```
from sympy import *
from pyinstrument import Profiler

m = ImmutableMatrix(200, 200, lambda i, j: i + j)

profiler = Profiler()
profiler.start()

for i in range(m.rows):
    for j in range(m.cols):
        m[1, 1]

profiler.stop()

print(profiler.output_text(unicode=True, color=True))
```

I think that the slowdown is from accessing the basic attributes `rows`, `cols` and `_mat`

```
  _     ._   __/__   _ _  _  _ _/_   Recorded: 09:47:53  Samples:  292
 /_//_/// /_\ / //_// / //_'/ //     Duration: 0.292     CPU time: 0.297
/   _/                      v3.0.3
```

So with the diff below, I was able to make it as fast as mutable matrix

```
  _     ._   __/__   _ _  _  _ _/_   Recorded: 09:46:42  Samples:  182
 /_//_/// /_\ / //_// / //_'/ //     Duration: 0.182     CPU time: 0.188
/   _/                      v3.0.3
```

```
diff --git a/sympy/matrices/immutable.py b/sympy/matrices/immutable.py
index b13c6871ae..5a9ae74931 100644
--- a/sympy/matrices/immutable.py
+++ b/sympy/matrices/immutable.py
@@ -59,14 +59,11 @@ def _new(cls, *args, **kwargs):
         if not isinstance(flat_list, Tuple):
             flat_list = Tuple(*flat_list)

-        return Basic.__new__(cls, rows, cols, flat_list)
-
-    @property
-    def _mat(self):
-        # self.args[2] is a Tuple.  Access to the elements
-        # of a tuple are significantly faster than Tuple,
-        # so return the internal tuple.
-        return self.args[2].args
+        obj = Basic.__new__(cls, rows, cols, flat_list)
+        obj.rows = int(rows)
+        obj.cols = int(cols)
+        obj._mat = flat_list.args
+        return obj

     def _entry(self, i, j, **kwargs):
         return DenseMatrix.__getitem__(self, (i, j))
@@ -101,18 +98,6 @@ def _eval_extract(self, rowsList, colsList):
         return self._new(len(rowsList), len(colsList),
                          Tuple(*(mat[i] for i in indices), sympify=False), copy=False)

-    @property
-    def cols(self):
-        return int(self.args[1])
-
-    @property
-    def rows(self):
-        return int(self.args[0])
-
-    @property
-    def shape(self):
-        return tuple(int(i) for i in self.args[:2])
-
     def is_diagonalizable(self, reals_only=False, **kwargs):
         return super(ImmutableDenseMatrix, self).is_diagonalizable(
             reals_only=reals_only, **kwargs)
(END)
```

So if `@property` comes with some slow down, would it be a viable change? And for general array-like containers for SymPy?
