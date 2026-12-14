# 8873: Assumptions: fix "be strict about commutativity"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8873](https://github.com/sympy/sympy/issues/8873) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2015-01-23 |
| **Updated** | 2023-03-20 |

## Body

When a Symbol is created, it forces `commutative=True` when commutativity is not specified.  
The current implementation of this (in `Symbol`) makes it difficult for later code such as `srepr()` to tell whether the user specified commutative=True or omitted it.  PR #8819 adds a hack to workaround but its not ideal.

There may be good reasons for all this, but probably it should not be done by Symbol.  Could the StdFactKB itself force the commutative assumption?  Or otherwise be fixed deeper in the assumptions system.

