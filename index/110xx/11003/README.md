# 11003: Disallow string input to API functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11003](https://github.com/sympy/sympy/issues/11003) |
| **State** | open |
| **Labels** | `Needs Decision`, `core`, `core.sympify` |
| **Opened** | 2016-04-13 |
| **Updated** | 2020-09-21 |

## Body

Most SymPy functions "accidentally" accept strings as input, because they call `sympify` on the input, and sympify converts strings to SymPy expressions. 

This would be somewhat of an API break, but I think we should disallow this. The problems with strings as input are outlined [here](https://github.com/sympy/sympy/wiki/Idioms-and-Antipatterns#strings-as-input). Additionally, it only works by accident, and for some functions, it doesn't work at all. 

I think we should remove it. We can use `_sympify` to convert expressions, which doesn't allow strings. Perhaps there's a better way, which prevents `sympify` from creeping back in. 

This is technically an API break, so we should consider if we want to run a deprecation cycle. It's not documented API, and I at least personally have stated several times that this could change at any time. Regardless, we should make the error message for string input clear that strings can be converted to SymPy expressions via `sympify`. We may also want to copy the contents of [that wiki page](https://github.com/sympy/sympy/wiki/Idioms-and-Antipatterns#strings-as-input) to the official docs. 

