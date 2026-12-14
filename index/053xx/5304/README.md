# 5304: Name for "Undefined functions"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5304](https://github.com/sympy/sympy/issues/5304) |
| **State** | open |
| **Labels** | `Bug`, `Needs Decision`, `core`, `functions`, `imported` |
| **Opened** | 2011-03-04 |
| **Updated** | 2019-04-24 |

## Body

There's already a pull request under way that gives "undefined functions" (i.e. the objects returned from Function("f") and the like) their own class, called "UndefinedFunction" for now, cf. https://github.com/sympy/sympy/pull/102 but there are a few more simple improvements to consider:
* The name is rather silly. These objects could be called just "Functions" but the name is already taken to designate something that isn't a function.
* Identifying "undefined functions" was only possible by setting an 'undefinedFunction' attribute and checking for its presence. This should be replaced with isinstance().
* The constructor takes a 'signature' argument that seems unused. Can it be removed safely?

Original issue for #5304: http://code.google.com/p/sympy/issues/detail?id=2205
Original author: https://code.google.com/u/101272611947379421629/
Original owner: https://code.google.com/u/101272611947379421629/

