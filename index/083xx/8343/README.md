# 8343: Unstable submodule

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8343](https://github.com/sympy/sympy/issues/8343) |
| **State** | open |
| **Labels** | `Enhancement`, `Needs Decision` |
| **Opened** | 2014-10-28 |
| **Updated** | 2014-12-11 |

## Body

At the mentor summit, someone noted that they have an unstable submodule for their library, which they merge things into before they are finished. I think this could be useful for SymPy. It would allow us to merge many things much earlier than we otherwise would, because they wouldn't have to be completely finished or thought out yet. 

Anything in `sympy.unstable` would have no guarantees of API stability. They could even be deleted completely. We can also reduce the requirement of testing and documentation for the module. 

Another way that it could be implemented would be to put the functionality in the normal place, but to raise a warning that it is unstable. 

Of course, code outside the unstable module would not be allowed to use functions from within the unstable module, but this would be no worse than the current situation where unstable code lives in pull requests. 

