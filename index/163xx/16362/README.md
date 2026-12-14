# 16362: Set iteration can return booleans

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16362](https://github.com/sympy/sympy/issues/16362) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2019-03-20 |
| **Updated** | 2019-09-25 |

## Body

For example 

```py
>>> list(Intersection(FiniteSet(x), FiniteSet(y)))
[Contains(x, {y}), Contains(y, {x})]
>>> list(Intersection(FiniteSet(x), Reals))
[(x > -oo) & (x < oo)]
```

The problem here is that `Contains` and `And` are booleans, so they aren't actually elements of the set (the elements of the set are numbers, not booleans). 

See also https://github.com/sympy/sympy/pull/10249.

I would suggest raising a TypeError in this case. That would match the behavior of `in` (`__contains__`) and `bool` on relationals (like `bool(x < y)`).

I initially had a commit to do this at https://github.com/sympy/sympy/pull/16344/commits/ff65f86f9da9d848805d944c6d02f9d41c791ace, but it leads to some test failures in the integration tests, because `_eval_interval` iterates over the singularities, which are from solveset.

I think we need a way to iterate over elements that isn't strict (but doesn't return booleans, that is just mathematically wrong), and a way that is. I'm not sure which should be the default for `__iter__`. 

Also one comment on the above commit, it should be TypeError, not ValueError, to match `Set.__contains__` and `Relational.__bool__`.
