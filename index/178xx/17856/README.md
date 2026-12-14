# 17856: Should Integers, Naturals etc subclass Range?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17856](https://github.com/sympy/sympy/issues/17856) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2019-11-06 |
| **Updated** | 2020-01-27 |

## Body

In the same way that `Reals` is a subclass of `Interval` I think it might be useful for `Integers`, `Naturals`, `Naturals0` to be subclasses of `Range`.

The advantage of doing this is that it unifies the logic for handling intersections etc. With `multipledispatch` we potentially need code for the full Cartesian product of different `Set` class combinations. Almost all of the code currently in the `Naturals`, `Naturals0` and `Integers` classes would be unneeded if we did this and most other references to them in intersect/union code could go as well.

We could make it so that e.g. `Range(oo)` automatically evaluates to `Naturals0` so that when relevant the results of intersections, unions etc. comes back as one of the standard sets.

The only code I can see that doesn't quite work with Range is `Integers.__iter__` which currently produces `0,1,-1,2,-1,...` whereas `Range(-oo,oo).__iter__` currently raises. I don't know if it makes sense to define iteration for a `Range` with an infinite start and I'm actually unsure whether there is any particular use in iterating over `Integers` anyway (apart from the fun of it :) )
