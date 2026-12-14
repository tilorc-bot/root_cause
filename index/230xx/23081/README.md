# 23081: Use of unnecessary fully qualified names in the documentation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23081](https://github.com/sympy/sympy/issues/23081) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2022-02-16 |
| **Updated** | 2025-07-18 |

## Body

The documentation is full of functions and classes that are referenced with fully qualified names. For example, at https://docs.sympy.org/dev/modules/sets.html, you'll see the definitions as `sympy.sets.set.Set`, `sympy.sets.set.Interval` and so on. 

This is problematic for any function or class that is present in the top-level `sympy` namespace. We want users to use `sympy.Set`, `sympy.Interval`, and so on. The specific submodule `sympy.sets.set` should be an implementation detail only that users should not be relying on. The extensive use of this in the docs makes it hard to even say that submodules like `sympy.sets.set` *are* an internal detail, even though they really should be. See https://github.com/sympy/sympy/issues/23037.

Additionally, this means that anyone referencing these classes in other Sphinx docstrings will need to reference them by fully qualified name. This is both annoying for the person writing the docstring, who needs to lookup exactly where a given class lives, and also makes it harder to read (for instance, look at the "see also" section for `Set.kind` https://docs.sympy.org/dev/modules/sets.html#sympy.sets.sets.Set.kind, which lists every Set subclass, but in a way that is difficult to read because it uses fully qualified names everywhere. 

This is actually fixable for normal cross references by using the `~.` syntax, e.g., ``` :class:`~.Interval` ```. But this is also annoying to type, and very few people know about it. If you want anything other than that you have to use the general RST link syntax which is even more annoying, e.g., to make `sympy.Interval`, you have to use ``` `sympy.Interval <sympy.sets.set.Interval>`_ ``` (it's even more complicated if you want `sympy.Interval` to be in code text because RST does not allow easily nesting markup). 

I've been investigating if there are ways we can fix this. For RST files where the classes are listed explicitly, you can put

```rst
.. currentmodule:: sympy
```

above any `autoclass` and `autofunction` calls, and it will make them use `sympy.name` instead of the fully-qualified name. For instance, 

```diff
diff --git a/doc/src/modules/sets.rst b/doc/src/modules/sets.rst
index 169c983d44..6b7fdfe9a2 100644
--- a/doc/src/modules/sets.rst
+++ b/doc/src/modules/sets.rst
@@ -9,6 +9,8 @@ Basic Sets

 .. automodule:: sympy.sets.sets

+.. currentmodule:: sympy
+
 Set
 ^^^
 .. autoclass:: Set
```

However, this still has problems:

- It only works for explicitly listed names. For the docs that use

  ```rst
  .. automodule:: sympy.mod
     :members:
  ```

  it does not work. It might be possible to require always listing explicitly all names, but we would have to rely on manually testing documentation coverage using `make coverage` or `bin/coverage_doctest.py` to ensure every function is included in the RST (which to be fair we already ought to be doing anyway).
- It does not completely remove the need to use the `~.` trick for cross references.

Another thing that we can do is to set

```py
add_module_names = False
```

in `conf.py`. This will make it so that the headers for all the functions and classes do not show the module name. However,
- We do want to show the module name in instances where the function/class is not in the top-level namespace (for instance, anything in sympy.physics).
- This does not seem to affect the cross-referencing problem. It only affects how the function/class definition appears.

There is also a `python_use_unqualified_type_names` option, which seems related but I can't figure out if it does anything at all. Whatever it does, it doesn't seem to help with this problem. 

I haven't looked into the autodoc source code yet to see if there isn't some hidden way to fix this that isn't documented in the Sphinx documentation. However, I suspect to really get a good fix for this, we are going to need to write a custom Sphinx extension that hooks into autodoc. Ideally, autodoc would just show the least qualified name it can. So instead of always requiring `sympy.a.b.X`, it would try `sympy.X` and if it isn't in that namespace, it would try `sympy.a.X`, and only if it isn't there would it use the fully-qualified `sympy.a.b.X`. Additionally, I would really like it if simply writing ``` :ref:`X` ``` always first tried `sympy.X` (and maybe also `currentmodule.X`). It would also be nice if it could be smarter about how cross-referencing methods worked, especially for methods that are defined in multiple places. 
