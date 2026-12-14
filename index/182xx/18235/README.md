# 18235: Flake8 and mypy comments

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18235](https://github.com/sympy/sympy/issues/18235) |
| **State** | open |
| **Labels** | `Flake8`, `mypy` |
| **Opened** | 2020-01-05 |
| **Updated** | 2020-01-09 |

## Body

I'm almost at the point of making the sympy codebase flake8 warning free (with the exception of rubi and autolev which are blacklisted). I've just hit a new snag though which is that @Upabjojr's recent PR for tensor adds some mypy type-hints in comments and it seems that flake8 picks up on these and gives warnings e.g.:
```
sympy/tensor/tensor.py:231:34: F821 undefined name 'List'
sympy/tensor/tensor.py:1961:9: F901 'raise NotImplemented' should be 'raise NotImplementedError'
sympy/tensor/tensor.py:1966:9: F901 'raise NotImplemented' should be 'raise NotImplementedError'
sympy/tensor/tensor.py:1970:9: F901 'raise NotImplemented' should be 'raise NotImplementedError'
sympy/tensor/tensor.py:1973:34: F821 undefined name 'List'
sympy/tensor/tensor.py:1974:9: F901 'raise NotImplemented' should be 'raise NotImplementedError'
sympy/tensor/tensor.py:2310:34: F821 undefined name 'List'
sympy/tensor/tensor.py:2403:34: F821 undefined name 'Set'
sympy/tensor/tensor.py:2408:46: F821 undefined name 'Set'
sympy/tensor/tensor.py:2409:68: F821 undefined name 'List'
sympy/tensor/tensor.py:2409:68: F821 undefined name 'Set'
sympy/tensor/tensor.py:2788:29: F821 undefined name 'List'
sympy/tensor/tensor.py:2794:34: F821 undefined name 'List'
sympy/tensor/tensor.py:3316:34: F821 undefined name 'List'
```
I'm not sure how these should be fixed given that we (presumably) don't want mypy as a runtime dependency.

(The warnings about `raise NotImplemented` are valid)
