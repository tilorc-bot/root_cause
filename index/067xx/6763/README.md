# 6763: Make Symbol better for subclasses

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6763](https://github.com/sympy/sympy/issues/6763) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported`, `stats` |
| **Opened** | 2013-02-24 |
| **Updated** | 2021-11-19 |

## Body

```
There are a lot of classes, both in the core and outside, that either subclass from Symbol, or should.  For example, in the core there is Wild and Dummy.  Outside the core there are classes in the mechanics and quantum modules, and there's RandomSymbol in the stats module (which currently doesn't subclass from Symbol).  There are probably also classes in the matrix expressions module.

According to Matthew, RandomSymbol has issues if you try to subclass from Symbol.   We should fix Symbol to be more amenable to subclassing. Either that, or make it clear what sorts of things should subclass from Symbol and what shouldn't. 

Matthew, can you be more specific about what happens if you try to subclass RandomSymbol from Symbol?
```

Original issue for #6763: http://code.google.com/p/sympy/issues/detail?id=3664
Original author: https://code.google.com/u/asmeurer@gmail.com/

