# 5891: Investigate how to employ complexity measures in functions like trigsimp(), etc.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5891](https://github.com/sympy/sympy/issues/5891) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2011-10-26 |
| **Updated** | 2021-11-19 |

## Body

simplify() already implements measure argument and uses it to choose over alternative expressions given by pairs of specific simplification routines. However, those specific simplification routines (like trigsimp()) don't support measure argument and make arbitrary built-in choices when simplifying expressions. This leads to simplification results that are dependent on the implicit measure built-in into a particular simplification step of a function. Those functions should use a measure to verify whether a candidate simplified expression is really simpler than an input expression. Investigate how to implement measures in those functions (at least in trigsimp()) to avoid combinatorial explosion of choices. You may have to employ optimization techniques like greedy algorithms, dynamic programming, meta heuristics, etc. Prepare sample non-trivial inputs, measures and outputs that can be used as tests for the algorithm(s) you will propose.

Original issue for #5891: http://code.google.com/p/sympy/issues/detail?id=2792
Original author: https://code.google.com/u/101069955704897915480/

