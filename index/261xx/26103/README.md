# 26103: Add capability to have equation labels for latex ouput

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26103](https://github.com/sympy/sympy/issues/26103) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-01-21 |
| **Updated** | 2024-01-23 |

## Body

When using the "equation" mode in latex printing  in a Jupyter notebook it would be useful to be able to label equations so they can be referred to in the markdown for static output.

The use case I'm mostly interested in is pdf output using "jupyter nbconvert".

I have hacked this in with the following interface using the code at the end of this message.

```
ex = a*x**2 + b*x +c
init_printing(latex_mode="equation", label='quadratic')
display(ex)
```

Now the equation can be referenced using `\ref{quadratic}` or `\eqref{quadratic}` in a notebook markdown cell.

init_printing() needs to be called to set the equation reference before every display() call. Once init_printing() is called with a label argument it will persist thereafter. This is kind of clunky but it gets the job done. A better interface would be to add the label to the display() call but that is not part of Sympy and would be a lot more complicated to implement. 

Perhaps someone could suggest a more elegant way to implement this?

```
--- a/sympy/printing/latex.py
+++ b/sympy/printing/latex.py
@@ -167,6 +167,7 @@ class LatexPrinter(Printer):
         "min": None,
         "max": None,
         "diff_operator": "d",
+        "label": "", 
     }
 
     def __init__(self, settings=None):
@@ -272,7 +273,10 @@ def doprint(self, expr) -> str:
             return r"$$%s$$" % tex
         else:
             env_str = self._settings['mode']
-            return r"\begin{%s}%s\end{%s}" % (env_str, tex, env_str)
+            label = self._settings['label']
+            if label:
+                label = r"\label{%s}" % (label)
+            return r"\begin{%s}%s%s\end{%s}" % (env_str, tex, label, env_str)
 
     def _needs_brackets(self, expr) -> bool:
         """
```
