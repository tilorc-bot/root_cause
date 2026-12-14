# 5305: plus-minus object

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5305](https://github.com/sympy/sympy/issues/5305) |
| **State** | open |
| **Labels** | `Enhancement`, `core`, `imported` |
| **Opened** | 2011-03-06 |
| **Updated** | 2025-01-03 |

## Body

Do others think this would be useful?

I think we should have an object that represents plus-minus (±), and another to represent minus-plus (∓) .  
They would probably be called pm and mp or something.  The behavior would be
```
>>> a = pm*x
>>> a
±⋅x
>>> -a
∓⋅x
```
There are many cases where you want to keep track of two expressions that differ only by a plus/minus sign somewhere in the expression (like conjugates or something), and I think an object like this would be useful.

Original issue for #5305: http://code.google.com/p/sympy/issues/detail?id=2206
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

