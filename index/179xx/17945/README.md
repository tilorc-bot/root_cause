# 17945: Look into using type hints

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17945](https://github.com/sympy/sympy/issues/17945) |
| **State** | open |
| **Labels** | `Code quality`, `mypy`, `pyright`, `typing` |
| **Opened** | 2019-11-21 |
| **Updated** | 2026-11-05 |

## Body

We should investigate if adding type hints to the codebase can help us. 

I don't have any further thoughts on how this should look like or even if it's a good idea. I haven't really used type hints much myself. I know that they can be useful for documentation, but I don't know if any of the static type checking tools can do much with SymPy, given how dynamic the code is. Also most types in SymPy would just be "Expr", or maybe "Symbol". But perhaps it can be of some real use. Please discuss it here if you have any thoughts.

It will probably be better to not merge anything until https://github.com/sympy/sympy/issues/17943 is fixed (until we drop Python 2 testing from Travis). That way we can use the Python 3 syntax for type hints. However, if someone wants to work on this before then, you can start a PR that just won't be merged until later. 
