# 19992: `commutative` assumption needs to be renamed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19992](https://github.com/sympy/sympy/issues/19992) |
| **State** | open |
| **Labels** | `assumptions`, `core` |
| **Opened** | 2020-08-21 |
| **Updated** | 2021-01-05 |

## Body

`is_commutative` and `Q.commutative` is used to indicate whether the expression is commutative with respect to multiplication.
However, commutativity is property of operator, not expression. [https://en.wikipedia.org/wiki/Commutative_property](https://en.wikipedia.org/wiki/Commutative_property)

What current `commutative` indicates is, in fact, that the expression being a scalar in vector space (or in algebra). I think `is_commutative` can be unified with existing `is_scalar` property.
