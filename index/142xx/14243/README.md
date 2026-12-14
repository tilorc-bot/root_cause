# 14243: Python 2 performance regression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14243](https://github.com/sympy/sympy/issues/14243) |
| **State** | open |
| **Labels** | `Performance`, `core` |
| **Opened** | 2018-02-17 |
| **Updated** | 2019-10-29 |

## Body

Ever since https://github.com/sympy/sympy/pull/12945, there has been a serious performance regression in Python 2. This is because `BasicMeta.__eq__` now does `type(self) != type(other)`, which calls `type(self).__cmp__(type(other))`, resulting calling the class ordering code, which can be quite slow. This means any code that compares classes is slow. As an example, the [lambdify benchmark](https://github.com/sympy/sympy_benchmarks/blob/master/benchmarks/lambdify.py) is 2-3x slower thanks to [this pull request](https://github.com/sympy/sympy/pull/13822/files#diff-219b534d2e61abc866624253d99312da), which adds three class comparison checks in the main printer dispatcher. 

You can test this in the sympy_benchmarks repo by running `asv compare sympy-1.1.1 master` for Python 2 and 3. 

I have started an attempt at the removal of the ordering of classes, which we [want to do anyway](https://github.com/sympy/sympy/issues/4269), [here](https://github.com/sympy/sympy/pull/13059), but the progress has been very slow, because there are a lot of little issues to fix, some of which are quite major.  So I doubt I will be able to finish that pull request any time soon. 

We could temporarily revert https://github.com/sympy/sympy/pull/12945. The feature is nice, but not necessary. It basically enables the syntactic sugar `Function('f', real=True)`. You can still achieve the same with 

```py
class f(Function):
    is_real = True
```

The change is new since the last release (1.1.1), so it wouldn't be a regression.

I am also thinking of trying to remove `__cmp__` without removing the ordering that is used in other places such as `as_ordered_terms`. In other words, rename `__cmp__` so that the `as_ordered_terms` ordering still uses the ordering of classes, but basic class `==` comparisons do not. I have not tried this yet, so I don't know if it will work, but if it does, it could be a nice stopgap to fix the performance regression before we do a release. 
