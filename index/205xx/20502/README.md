# 20502: We shouldn't use .. [1], .. [2] for references 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20502](https://github.com/sympy/sympy/issues/20502) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2020-11-28 |
| **Updated** | 2020-12-04 |

## Body

https://docs.sympy.org/latest/documentation-style-guide.html#references-section

I think that this causes problems in migration to napoleon builder because it throws lots of duplicate reference errors.

Although writing references like `.. [1], .. [2]` looks fine solely in the docstring viewpoint, I see it causes problems for duplicate references maybe because it's used throughout all the sympy codebase or the documentation could be concatenated to single rst page technically.

The reason that our numpydoc builder runs fine is that it have some automatic renumbering of references
https://github.com/sympy/sympy/blob/8ec76cc615f73c3a525b9bd4b1f1a8c925dbdc06/doc/ext/numpydoc.py#L66-L86
But napoleon lacks that capability and I think that napoleon may expect to use `[#]` or `[*]` instead of `[1], [2]`
https://docutils.sourceforge.io/docs/user/rst/quickref.html#footnotes

Although we can use quick search-and-replace changes for changing this throughout all sympy codebase, I saw some sympy documentation is using those as actual symbolic references such as, so it's not always a good idea to search and replace whole  `[1]` to `[#]`
```
    Find the Euler-Lagrange equations [1]_ for a given Lagrangian.

    Parameters
    ==========
```
So it's better to carefully identify what kind of things should better be renamed to `[foo]_` and what kind of things should be replaced with `[#]`.
