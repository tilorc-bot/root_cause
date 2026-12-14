# 19080: Plotting a line with x and y as list

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19080](https://github.com/sympy/sympy/issues/19080) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2020-04-06 |
| **Updated** | 2020-04-10 |

## Body

Currently, I didn't find any function for plotting a line with the data points as a list i.e `xlist` and `ylist`. Looking into the `plotting` module, I see that there is a class already implemented in the `plot.py`, but is used nowhere in the file.
https://github.com/sympy/sympy/blob/116722f31a57dac8c7e9f30c6b46c034326958bd/sympy/plotting/plot.py#L555-L556

Probably this can be used as:
```diff
diff --git a/sympy/plotting/plot.py b/sympy/plotting/plot.py
index f62cba1a3d..770002c337 100644
--- a/sympy/plotting/plot.py
+++ b/sympy/plotting/plot.py
@@ -555,12 +555,12 @@ def get_color_array(self):
 class List2DSeries(Line2DBaseSeries):
     """Representation for a line consisting of list of points."""

-    def __init__(self, list_x, list_y):
+    def __init__(self, list_x, list_y, **kwargs):
         np = import_module('numpy')
         super(List2DSeries, self).__init__()

         self.list_x = np.array(list_x)
         self.list_y = np.array(list_y)
-        self.label = 'list'
+        self.label = kwargs.get('label', None) or 'list'

     def __str__(self):
         return 'list plot'
@@ -2258,3 +2258,12 @@ def check_arguments(args, expr_len, nb_of_free_symbols):
                     raise ValueError("The ranges should be a tuple of "
                                      "length 3, got %s" % str(arg[i + expr_len]))
         return args

+
+
+def plot_list(x_list, y_list, **kwargs):
+    show = kwargs.pop('show', True)
+    series = List2DSeries(sympify(x_list), sympify(y_list), **kwargs)
+    plots = Plot(series, **kwargs)
+    if show:
+        plots.show()
+    return plots
```
possbily will be able to use as
![Screenshot from 2020-04-06 17-31-15](https://user-images.githubusercontent.com/55887635/78556993-9f517a80-782d-11ea-81e3-ae1e0257da34.png)

