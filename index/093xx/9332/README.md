# 9332: Basic.compare uses (l > r) - (l < r)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9332](https://github.com/sympy/sympy/issues/9332) |
| **State** | open |
| **Labels** | `Performance`, `core` |
| **Opened** | 2015-04-23 |
| **Updated** | 2019-03-22 |

## Body

The `(l > r) - (l < r)` idiom has three problems that I think warrant no more using it:
- It exploits that `True - False` happens to have the same result as what `__cmp__` must return, an undocumented fact.
- It does not work in Python 3.4 (and possibly not in Python 3.x in general), because not all types are comparable to each other anymore. Most notably, `None` is no more comparable.
- It runs two comparisons, `<` and `>`. If `l` and `r` are large (e.g. if `_hashable_content` includes a `dict`), the doubled comparison overhead could become noticeable.

Work on this should probably start by checking whether the mechanisms in `Basic` for comparison and hashing are still needed at all.

