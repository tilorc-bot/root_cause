# 22291: Module relations for import

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22291](https://github.com/sympy/sympy/issues/22291) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2021-10-15 |
| **Updated** | 2021-10-18 |

## Body

There are quite a lot of cyclic import possibilities in the SymPy code base. Although it is probably very hard to get rid of all, it should at least be possible to define some relations between modules.

For top level imports, I believe that the following should hold (and be tested for so that we try to minimize the risk of later issues):

* sympy.utilities only imports from sympy.utilities (and standard Python libraries etc of course)
* sympy.core only imports from sympy.core and sympy.utilities

There is a bit of work to be done to achieve this. Primarily moving things from utilities to better parts of the code base.

The only major thing I can see (after a quick check) is the relation to sympy.logic, which is used in core quite a bit (enough to not want to have local imports everywhere). To some extent it would make sense to move the basic functionality, Boolean, And, Or, etc, to core (although there is already a core.logic). Things like simplify_logic and SOPForm etc can stay in sympy.logic.

There will of course be quite a lot of changes, so there may not be a good time to do this (without breaking many PRs). But at least it can be worth to have a discussion
