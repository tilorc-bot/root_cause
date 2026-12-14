# 8057: Relational: _eval_relation is documented as being for reals but used generally

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8057](https://github.com/sympy/sympy/issues/8057) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2014-09-18 |
| **Updated** | 2019-03-24 |

## Body

Notably, `Eq._eval_relation` uses `==` which is then wrong if used for general inputs.

Doesn't matter much for the `_Inequality`, but the various `doit` code is a bit confused about this.

But most egregious abuse is my fault in `_Inequality.__new__`.

I will refactor a bit but wanted an issue to keep track of it.

