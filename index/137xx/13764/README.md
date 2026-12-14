# 13764: Explicitly support a range of versions of all mandatory and optional dependencies

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13764](https://github.com/sympy/sympy/issues/13764) |
| **State** | open |
| **Labels** | `external` |
| **Opened** | 2017-12-18 |
| **Updated** | 2019-02-27 |

## Body

SymPy is a major scientific Python package and releases about once a year. We depend on:

Required:

- mpmath

Optional:

- setuptools
- gmpy
- numpy
- scipy
- matplotlib
- theano
- IPython/Jupyter
- Mathjax
- Cython
- llvm/llvmlite
- tensorflow
- SymEngine
- various compilers
- all languages our code printers support
- matchpy
- (add more here I've missed)

I propose that SymPy should support a range of versions for each dependency to minimize dependency issues for our users. In particular, SymPy should support all released versions of any dependency that were released in the time period that spans the time from the SymPy release before last or dependencies from the last two years (in case SymPy releases faster), which ever is larger. This means that SymPy 1.2 would support dependencies that were released since SymPy 1.0. This means we would support dependencies that are up to 2 years old.

These bounds should be specified explicitly in our setup.py and our conda-forge recipe.

Thoughts?
