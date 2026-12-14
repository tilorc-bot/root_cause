# 18091: Move stuff out of utilities to disentangle sympy packages

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18091](https://github.com/sympy/sympy/issues/18091) |
| **State** | open |
| **Labels** | `utilities` |
| **Opened** | 2019-12-21 |
| **Updated** | 2020-01-02 |

## Body

I've been thinking about how to reorganise things in SymPy to remove some of the problems with cyclic imports. I think that we need to define in some way the order of which package depends on which others and rearrange the import logic so that it isn't necessary to create cyclic imports. 

There are some parts of SymPy that don't need to depend on anything else in SymPy and so should probably be moved out to some top-level independent packages. A good example of this is the testing code. Currently this is in sympy/utilities but that means that just importing the test code also imports things like lambdify and iterables (which imports core) and so on. Similarly the compatibility package is in sympy.core.compat so it can't be imported without importing core.

After those the next big component that we should try to isolate is core. There are too many imports from core to outside of core. Attempting to isolate core I first tried to estimate the number of external imports from core:
```python
import os
import subprocess

def count(p):
    return int(subprocess.check_output("git grep 'sympy.%s' sympy/core | grep -v tests | wc -l" % p, shell=True))

counts = sorted(((count(p), p) for p in os.listdir('sympy')), reverse=True)

for count, pkg in counts:
    print(pkg, count)
```
This gives:
```
core 223
utilities 41
polys 40
simplify 35
functions 31
series 11
ntheory 11
sets 9
solvers 7
calculus 6
matrices 5
logic 5
printing 4
integrals 4
physics 3
parsing 3
concrete 3
assumptions 3
tensor 2
deprecated 2
external 1
vector 0
unify 0
this.pyc 0
this.py 0
strategies 0
stats 0
sandbox 0
release.pyc 0
release.py 0
plotting 0
multipledispatch 0
mpmath 0
liealgebras 0
interactive 0
holonomic 0
geometry 0
galgebra.pyc 0
galgebra.py 0
discrete 0
diffgeom 0
crypto 0
conftest.pyc 0
conftest.py 0
combinatorics 0
codegen 0
categories 0
benchmarks 0
algebras 0
abc.pyc 0
abc.py 0
__pycache__ 0
__init__.pyc 0
__init__.py 0
```
So the most imported external package from core is utilities, followed by polys, simplify, and functions.

Looking into the utilities package you can see that it is a motley collection of things:
```
$ ls sympy/utilities/
__init__.py		codegen.py		iterables.py		mathml			pytest.pyc		source.pyc
__init__.pyc		codegen.pyc		iterables.pyc		memoization.py		quality_unicode.py	tests
__pycache__		decorator.py		lambdify.py		memoization.pyc		quality_unicode.pyc	timeutils.py
_compilation		decorator.pyc		lambdify.pyc		misc.py			randtest.py		timeutils.pyc
autowrap.py		enumerative.py		magic.py		misc.pyc		randtest.pyc		tmpfiles.py
autowrap.pyc		enumerative.pyc		magic.pyc		pkgdata.py		runtests.py		tmpfiles.pyc
benchmarking.py		exceptions.py		matchpy_connector.py	pkgdata.pyc		runtests.pyc
benchmarking.pyc	exceptions.pyc		matchpy_connector.pyc	pytest.py		source.py
```

I think that given that this package has things like lambdify, autowrap, matchpy_connector, etc we should move anything that might be needed by core or doesn't need to depend on anything else out.

Specifically I think that:

1. Everything to with testing should be moved out of sympy.utilities to a sympy.testing package which should itself have no dependencies on the rest of sympy (except compat - which should be moved out of core).

2. The sympy.utilities.exceptions and sympy.utilities.misc modules should be moved out of utilities and into their own top-level package along with compat - perhaps it could be called `sympy._internal` or something so it's clear that end-user API doesn't belong there.

3. The iterables package could be made not to depend on anything else with a few changes. It is the most common import needed by core so it could go into core or it could go to another top-level package and be made not to depend on core.

4. `MPMATH_TRANSLATIONS` could be moved from `sympy.utilities.lambdify` to `sympy.core.function` or `sympy.core.evalf`.

5. The `postorder_traversal` function can be moved from `sympy.utilities.iterables` to `sympy.core.basic` to go with `preorder_traversal`.

6. The `sympy.utilities.decorators` module doesn't really make sense. Code should be grouped by purpose rather than by the fact that is defines something like a decorator. The things from here can be moved to other places. The `doctest_depends_on` decorator should go in `_internal`. The `memoize_property` decorator can also go there (although most uses of it seem unnecessary). The threaded and mpmath decorators should go somewhere else.

After this the `utilities` package would contain: codegen, lambdify, autowrap, matchpy_connector etc. There would be a new `testing` package, a new `_internal` package and a few things would move around. The idea then is that there are different levels of dependence:

1. The `_internal` package depends on nothing else in sympy. All of the rest of sympy can depend on it for key things like compat and exceptions.

2. The `testing` package only depends on `_internal` and could be used for testing anything without any need for core or anything else to exist.

3. The core ideally would depend only on `_internal` but the changes I suggest here are just to ensure that it should not depend on `utilities`. Further work would be needed to disentangle other packages from `core`.

4. `utilities` and many other things can depend on `core` and `_internal`.
