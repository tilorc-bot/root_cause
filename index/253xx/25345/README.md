# 25345: Should the Q.ne predicate be removed from the new assumptions?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25345](https://github.com/sympy/sympy/issues/25345) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-07-09 |
| **Updated** | 2023-07-16 |

## Body

The existence of `Q.ne` feels redundant to me because `Q.ne(x, y)` is equivalent to `~Q.eq(x, y)`. Why have a predicate that's not necessary?

One argument I can think of for keeping it is that from a user's perspective it might be more convenient to write `Q.ne(x, y)`  but this isn't particularly compelling to me.

Removing it would actually make `ask` slightly more powerful:
```
from sympy import ask, Q
from sympy.abc import x, y
ask(Q.eq(x, y), ~Q.ne(x, y)) # Returns None
```
However:
```
from sympy import ask, Q
from sympy.abc import x, y
ask(Q.eq(x, y), ~Q.eq(x, y)) # Returns False
```

Another option might be to allow users to give `Q.ne` as input to ask but simplify it to `~Q.eq` in the internals.
