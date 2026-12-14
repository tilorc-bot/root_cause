# 16262: divisors should return Integers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16262](https://github.com/sympy/sympy/issues/16262) |
| **State** | open |
| **Labels** | `Needs Decision`, `ntheory` |
| **Opened** | 2019-03-14 |
| **Updated** | 2019-03-16 |

## Body

See https://www.johndcook.com/blog/2019/03/14/irreducible-polynomials/. He has to use `sum(...)//n` instead of `sum(...)/n` because the computation produces floats. But if `divisors` returned `Integer` types, this wouldn't happen. 

In general, I think all number theory functions should return SymPy types. For those that return numbers, this is a consequence of https://github.com/sympy/sympy/issues/16244, but even `divisors`, which doesn't make sense to be symbolic, should as well in my opinion. That way the results of them combine the most naturally in larger expressions. 

Apparently this sort of thing has been discussed before. See https://github.com/sympy/sympy/issues/6981. So we should maybe reopen the discussion here before changing things. `factorint` is another example.
