# 17575: BooleanFunction._to_nnf looses order of the original arguments

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17575](https://github.com/sympy/sympy/issues/17575) |
| **State** | open |
| **Labels** | `logic` |
| **Opened** | 2019-09-03 |
| **Updated** | 2019-09-07 |

## Body

https://github.com/sympy/sympy/blob/ade4ebc63ecd9d3d08749b296a745c53b40d2743/sympy/logic/boolalg.py#L478-L496

Using `return cls(*argset) ` throws errors (stochastically), since placing the arguments in a `set` does not guarantee that unpacking the set returns the items in the insertion order.
