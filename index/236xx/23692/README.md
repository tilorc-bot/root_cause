# 23692: Trying to lambdify a physics vector kills the jupyter kernel

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23692](https://github.com/sympy/sympy/issues/23692) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2022-06-27 |
| **Updated** | 2022-06-27 |

## Body

I had many students try to lambdify a physics vector during their exam. This caused the Jupyter kernel to die in the Jupyter notebook version they were using. The code to reproduce would be something like:

```
In [6]: import sympy as sm; import sympy.physics.mechanics as me

In [7]: a = sm.symbols('a')

In [8]: r = me.ReferenceFrame('r')

In [9]: v = a*r.x

In [10]: sm.lambdify(a, v)
---------------------------------------------------------------------------
RecursionError                            Traceback (most recent call last)
<ipython-input-10-926096cc4e6e> in <cell line: 1>()
----> 1 sm.lambdify(a, v)

~/miniconda/lib/python3.8/site-packages/sympy/utilities/lambdify.py in lambdify(args, expr, modules, printer, use_imps, dummify, cse)
    781     # First find any function implementations
    782     if use_imps:
--> 783         namespaces.append(_imp_namespace(expr))
    784     # Check for dict before iterating
    785     if isinstance(modules, (dict, str)) or not hasattr(modules, '__iter__'):

~/miniconda/lib/python3.8/site-packages/sympy/utilities/lambdify.py in _imp_namespace(expr, namespace)
   1343     if hasattr(expr, 'args'):
   1344         for arg in expr.args:
-> 1345             _imp_namespace(arg, namespace)
   1346     return namespace
   1347 

~/miniconda/lib/python3.8/site-packages/sympy/utilities/lambdify.py in _imp_namespace(expr, namespace)
   1321     if is_sequence(expr):
   1322         for arg in expr:
-> 1323             _imp_namespace(arg, namespace)
   1324         return namespace
   1325     elif isinstance(expr, dict):

~/miniconda/lib/python3.8/site-packages/sympy/utilities/lambdify.py in _imp_namespace(expr, namespace)
   1321     if is_sequence(expr):
   1322         for arg in expr:
-> 1323             _imp_namespace(arg, namespace)
   1324         return namespace
   1325     elif isinstance(expr, dict):

... last 3 frames repeated, from the frame below ...

~/miniconda/lib/python3.8/site-packages/sympy/utilities/lambdify.py in _imp_namespace(expr, namespace)
   1343     if hasattr(expr, 'args'):
   1344         for arg in expr.args:
-> 1345             _imp_namespace(arg, namespace)
   1346     return namespace
   1347 

RecursionError: maximum recursion depth exceeded in comparison
```

In IPython it gives a recursion error and I couldn't reproduce on my computer with the latest jupyter notebook. The computers the students were using had Anconda 21.05 installed and they were using Jupyter notebook.

Regardless, I guess lambdify should reject and give a TypeError for expression types it doesn't support.
