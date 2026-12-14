# 20068: Use flake8-bugbear on Travis and fix warnings

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20068](https://github.com/sympy/sympy/issues/20068) |
| **State** | open |
| **Labels** | `Code quality`, `Flake8`, `Travis` |
| **Opened** | 2020-09-10 |
| **Updated** | 2020-09-10 |

## Body

See e.g. https://github.com/sympy/sympy/pull/20061#discussion_r485996905

Currently flake8 is used on most files under the sympy folder. Mostly it warns about unused variables and imports in code and also non-existent variables which can help to pick up on typos and helps to keep the imports up to date. This was recently extended to docstrings (#19374, #19406).

It would be good to pick up on some other things though such as the use of mutable default arguments. There is flake-mutable but it seems that it basically doesn't work e.g. https://github.com/ebeweber/flake8-mutable/issues/21. The recommendation there is to use flake8-bugbear instead.

I've listed all the warnings that show up when using flake8-bugbear below. If we agree that they should all be fixed then I think that maybe this can be marked as easy to fix although it's not as simple as #19374. Once the warnings are fixed we could enable the use of flake8-bugbear on Travis with:
```diff
diff --git a/.travis.yml b/.travis.yml
index b21eef3c3a..a578f95460 100644
--- a/.travis.yml
+++ b/.travis.yml
@@ -214,7 +214,7 @@ before_install:
       coverage debug sys;
     fi
   - if [[ "${TEST_FLAKE8}" == "true" ]]; then
-      pip install flake8;
+      pip install flake8 flake8-bugbear;
     fi
   - if [ "$TRAVIS_PYTHON_VERSION" == "3.8" ]; then
         pip uninstall -y Cython;
```

We can test this with
```console
$ pip install flake8-bugbear
```
The warnings from flake8-bugbear need to be enabled in setup.cfg with this diff:
```diff
diff --git a/setup.cfg b/setup.cfg
index 112c744bb4..f86e990e45 100644
--- a/setup.cfg
+++ b/setup.cfg
@@ -5,7 +5,7 @@ long_description_content_type = text/markdown
 [flake8]
 doctests = True
 ignore = F403
-select = F,E722
+select = F,E722,B
 exclude = sympy/parsing/latex/_antlr/*,
           sympy/parsing/autolev/_antlr/*,
           sympy/parsing/autolev/test-examples/*,
```
Then you can run
```console
$ flake8 sympy
```
and you will see a list of warnings. We can count the warning types with:
```
$ flake8 sympy > bugbear.txt
```
And then this Python script:
```python
from itertools import chain
import re
from collections import Counter
from pprint import pprint

with open('bugbear.txt') as fin:
    words = chain.from_iterable(map(str.split, fin))
    codes = (w for w in words if re.match('B\d\d\d', w))
    counts = Counter(codes)

pprint(counts)
```
There are 493 total warnings and the counts for individual warning codes are
```
Counter({'B007': 300,
         'B006': 76,
         'B305': 37,
         'B011': 29,
         'B008': 28,
         'B009': 7,
         'B004': 5,
         'B301': 5,
         'B010': 4,
         'B012': 1,
         'B014': 1})
```

B007 - unused loop variable
-----

There are 300 warnings of this type. An example:
```
sympy/series/gruntz.py:464:14: B007 Loop control variable 'expr' not used within the loop body. If this is intended, start the name with an underscore.
```
This is suggesting that if the loop variable is not used then it should have the throwaway name `_` or otherwise should begin with an underscore. The obvious fix is this:
```diff
diff --git a/sympy/series/gruntz.py b/sympy/series/gruntz.py
index 712e073f1d..487230990c 100644
--- a/sympy/series/gruntz.py
+++ b/sympy/series/gruntz.py
@@ -461,7 +461,7 @@ def moveup2(s, x):
     r = SubsSet()
     for expr, var in s.items():
         r[expr.xreplace({x: exp(x)})] = var
-    for var, expr in s.rewrites.items():
+    for var, _ in s.rewrites.items():
         r.rewrites[var] = s.rewrites[var].xreplace({x: exp(x)})
     return r
```
However probably a better fix in this particular case is just not using `.items()`:
```diff
diff --git a/sympy/series/gruntz.py b/sympy/series/gruntz.py
index 712e073f1d..d27230acfd 100644
--- a/sympy/series/gruntz.py
+++ b/sympy/series/gruntz.py
@@ -461,7 +461,7 @@ def moveup2(s, x):
     r = SubsSet()
     for expr, var in s.items():
         r[expr.xreplace({x: exp(x)})] = var
-    for var, expr in s.rewrites.items():
+    for var in s.rewrites:
         r.rewrites[var] = s.rewrites[var].xreplace({x: exp(x)})
     return r
```

B006 - mutable default argument
----

There are 76 warnings of this type. Example:
```
sympy/core/add.py:417:39: B006 Do not use mutable data structures for argument defaults.  They are created during function definition time. All calls to the function reuse this one instance of that data structure, persisting changes between them.
```
The fix could be this:
```diff
diff --git a/sympy/core/add.py b/sympy/core/add.py
index a37140b836..3676967abc 100644
--- a/sympy/core/add.py
+++ b/sympy/core/add.py
@@ -414,7 +414,9 @@ def _matches_simple(self, expr, repl_dict):
             return terms[0].matches(expr - coeff, repl_dict)
         return
 
-    def matches(self, expr, repl_dict={}, old=False):
+    def matches(self, expr, repl_dict=None, old=False):
+        if repl_dict is None:
+            repl_dict = {}
         return self._matches_commutative(expr, repl_dict, old)
```
Alternatively `matches` could pass the `None` on to `_matches_commutative` which could check for `None` in a similar way. Using mutable defaults like this is problematic and can lead to bugs if `repl_dict` is ever modified inside `_matches_commutative` or is ever returned directly to a caller from any function. We should definitely fix all of these.

B305 - Use `next(obj)` rather than `obj.next()`
----------

This is warning about using the Python 2 `.next()` iterator method rather than the `next` function in Python 3. Example:
```
sympy/printing/pretty/stringpict.py:109:16: B305 `.next()` is not a thing on Python 3. Use the `next()` builtin. For Python 2 compatibility, use `six.next()`.
```
There are a bunch of warnings about this in stringpict. They seem to be false positives in the sense that these classes have a `next` method that is not intended to be used for iteration. I guess that having a method name that conflicts with a standard method name like `next` is not ideal but then again `next` has been removed in Python 3 in favour of `__next__` precisely because it's not good to have special method names that can easily conflict with normal method names. We could select to ignore this error code.

B011 - Don't assert False
------------

This is warning about using `assert False` and suggesting to use `raise AssertionError` instead. Example:
```
sympy/utilities/tests/test_misc.py:98:9: B011 Do not call assert False since python -O removes these calls. Instead callers should raise AssertionError().
```
The example is from test code that looks like this:
```python
def test_translate_args():
    try:
        translate(None, None, None, 'not_none')
    except ValueError:
        pass # Exception raised successfully
    else:
        assert False
```
That could be changed to `raise AssertionError()` but again a better fix is possible. Whoever wrote that must have not known that we have the `raises` function for precisely this purpose. The fix is:
```diff
diff --git a/sympy/utilities/tests/test_misc.py b/sympy/utilities/tests/test_misc.py
index 5d57fad968..6eb747ae12 100644
--- a/sympy/utilities/tests/test_misc.py
+++ b/sympy/utilities/tests/test_misc.py
@@ -4,6 +4,7 @@
 import os
 
 from sympy.utilities.misc import translate, replace, ordinal, rawlines, strlines
+from sympy.testing.pytest import raises
 
 def test_translate():
     abc = 'abc'
@@ -90,12 +91,7 @@ def test_strlines():
 
 
 def test_translate_args():
-    try:
-        translate(None, None, None, 'not_none')
-    except ValueError:
-        pass # Exception raised successfully
-    else:
-        assert False
+    raises(ValueError, lambda: translate(None, None, None, 'not_none'))
 
     assert translate('s', None, None, None) == 's'
```

B008 - No function calls for default argument values
-----------

Example:
```
sympy/testing/runtests.py:1003:21: B008 Do not perform function calls in argument defaults.  The call is performed only once at function definition time. All calls to your function will reuse the result of that definition-time function call.  If this is intended, assign the function call to a module-level variable and use that variable as a default value.
```
This is complaining about
```python
def sympytestfile(filename, module_relative=True, name=None, package=None,
             globs=None, verbose=None, report=True, optionflags=0,
             extraglobs=None, raise_on_error=False,
             parser=pdoctest.DocTestParser(), encoding=None):
```
The suggestion is to do
```python
default_parser = pdoctest.DocTestParser()

def sympytestfile(filename, module_relative=True, name=None, package=None,
             globs=None, verbose=None, report=True, optionflags=0,
             extraglobs=None, raise_on_error=False,
             parser=default_parser, encoding=None):
```
That seems a reasonable change to me because it's slightly more explicit but I don't have strong views. Probably this is something that trips people up sometimes so maybe it would be good to have a test for it.

B009, B010 - Don't use getattr/serattr with constant attribute name
-------------

Example:
```
sympy/external/tests/test_sage.py:71:24: B009 Do not call getattr with a constant attribute value, it is not any safer than normal property access.
```
This saying that e.g. `getattr(x, 'value')` should just be `x.value`. I agree with that.

B004 - Don't use hasattr for `__call__`
------------

Example:
```
sympy/core/expr.py:3967:16: B004 Using `hasattr(x, '__call__')` to test if `x` is callable is unreliable. If `x` implements custom `__getattr__` or its `__call__` is itself not callable, you might get misleading results. Use `callable(x)` for consistent results.
```
There is a Python 3 builtin for checking if an object is callable which we can use now that Python 2 is dropped:
https://docs.python.org/3/library/functions.html#callable

B301 - don't use iteritems etc
----------

Example:
```
sympy/testing/tests/diagnose_imports.py:161:27: B301 Python 3 does not include `.iter*` methods on dictionaries. Remove the `iter` prefix from the method name. For Python 2 compatibility, prefer the Python 3 equivalent unless you expect the size of the container to be large or unbounded. Then use `six.iter*` or `future.utils.iter*`.
```
This is saying to use `d.keys()` rather than `d.iterkeys()` which is only present in Python 2.x. I agree with that since it won't work in Python 3 otherwise. The fact this hasn't already come up suggests that `diagnose_imports.py` isn't used or tested so we could also consider removing it.

B012 - Don't return from finally
--------

Example:
```
sympy/testing/runtests.py:284:9: B012 return/continue/break inside finally blocks cause exceptions to be silenced. Exceptions should be silenced in except blocks. Control statements can be moved outside the finally block.
```
Seems reasonable.

B014 - redundant exception types
--------

Example:
```
sympy/testing/runtests.py:2064:13: B014 Redundant exception types in `except (OSError, IOError):`.  Write `except ():`, which catches exactly the same exceptions.
```
This is reasonable although the error message it garbled. The point is this:
```
>>> issubclass(IOError, OSError)
True
```
That means that `except OSError` will catch any instance of `IOError` so it doesn't also need to be listed.
