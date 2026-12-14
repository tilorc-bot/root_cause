# 23202: Dropping "all" `__ne__` methods?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23202](https://github.com/sympy/sympy/issues/23202) |
| **State** | open |
| **Labels** | `Code quality` |
| **Opened** | 2022-03-02 |
| **Updated** | 2023-01-02 |

## Body

Quite a few of the `__ne__` methods look like:
https://github.com/sympy/sympy/blob/0bc2587aef09ab150bd408b7cd9e08baf7b5fd9c/sympy/polys/polytools.py#L4251-L4252

In Python 3 one get an inverted `__eq__` for free, so no need to implement it if it just looks like that.

Are there any arguments against just deleting all methods that looks like that (and maybe some more that are effectively the inversion of the `__eq__` method)? (As long as the tests pass etc.)

See, e.g.
* https://stackoverflow.com/questions/4352244/should-ne-be-implemented-as-the-negation-of-eq
* https://bugs.python.org/issue4395

