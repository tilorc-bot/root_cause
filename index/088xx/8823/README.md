# 8823: Proposition: a domain of a function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8823](https://github.com/sympy/sympy/issues/8823) |
| **State** | open |
| **Labels** | `core`, `functions` |
| **Opened** | 2015-01-14 |
| **Updated** | 2019-03-22 |

## Body

I believe we should have the notion of a domain of a function. In fact, I think that every expression should have a `.domain` method, which receives a tuple of symbols, and returns a domain (partial to the cartesian product set). There can be more than one method to implement a `domain`, but it would be the best to implement it as `Set` instances.

So, for example:
- the domain of every expression with respect to a symbol which is not part of that expression will be `UniversalSet`
- the domain of every symbol with respect to itself will be the domain which encapsulates its assumptions (for example, if `x` is known to be real, its domain will be `S.Reals`, etc.)
- operators and functions will have helpers (at least if this is going to be implemented in the old-assumptions way) like `_eval_domain(self, *symbols)` that given `.args` and `*symbols` will know to return a new domain; for example, if `x` is real, `1/x` will know to return the domain `Or(x < 0, x > 0)`.
- `1/(x+y)` should know to return a domain in which every pair `x,y` is an element unless `x+y==0`.

In fact, this is a bit more involved: I guess we should implement fuzzy sets instead, to allow sets which return `True`, `False` or `None` for containment, since sometimes we simply don't know.

