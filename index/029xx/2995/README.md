# 2995: Add cardinality to sets

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2995](https://github.com/sympy/sympy/issues/2995) |
| **State** | open |
| **Labels** | `Needs Decision`, `sets` |
| **Opened** | 2014-03-04 |
| **Updated** | 2021-04-17 |

## Body

Sets of discrete elements should know how many elements they contain.  This is relevant for `FiniteSet, ProductSet, Integers, Naturals, Range` and probably others that I'm forgetting.  Probably all non-iterable sets should have cardinality `oo`.  

