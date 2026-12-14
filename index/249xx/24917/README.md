# 24917: Matrix() has no docstring

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24917](https://github.com/sympy/sympy/issues/24917) |
| **State** | open |
| **Labels** | `Documentation`, `matrices` |
| **Opened** | 2023-03-15 |
| **Updated** | 2023-03-31 |

## Body

I forgot how to construct matrix entries with a lambda so I did:

```
In [1]: import sympy as sm
In [4]: sm.Matrix?
Init signature: sm.Matrix(*args, **kwargs)
Docstring:      Matrix implementation based on DomainMatrix as the internal representation
File:           ~/src/sympy/sympy/matrices/dense.py
Type:           type
Subclasses:     RawMatrix
```

and was quite surprised to find zero information on how to initialize a matrix object. It is also a bit confusing that it references a `DomainMatrix`. As an end user just needing relevant documentation in an IPython terminal, this seems to be an oversight. I vaguely remember that this used to give some useful information. My suggestion is that a full docstring be added to show how to, at least, initialize a Matrix object. This is from SymPy tip of master as of now.

