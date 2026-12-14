# 16050: add hints to docs regarding SPHINX?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16050](https://github.com/sympy/sympy/issues/16050) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2019-02-22 |
| **Updated** | 2019-02-26 |

## Body

@asmeurer commented elsewhere:

> ... a helpful tip for anyone working on the Sphinx docs. The following temporary change will make the docs build a lot faster

```diff
diff --git a/doc/src/conf.py b/doc/src/conf.py
index d972ff7cbb..854e9e5d4e 100644
--- a/doc/src/conf.py
+++ b/doc/src/conf.py
@@ -22,7 +22,7 @@

 # Add any Sphinx extension module names here, as strings. They can be extensions
 # coming with Sphinx (named 'sphinx.addons.*') or your custom ones.
-extensions = ['sphinx.ext.autodoc', 'sphinx.ext.viewcode',
+extensions = ['sphinx.ext.autodoc', #'sphinx.ext.viewcode',
               'sphinx.ext.mathjax', 'numpydoc', 'sympylive',
               'sphinx.ext.graphviz', 'matplotlib.sphinxext.plot_directive']
```

