# 16458: symbolic parallel computing.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16458](https://github.com/sympy/sympy/issues/16458) |
| **State** | open |
| **Labels** | `Enhancement`, `Performance` |
| **Opened** | 2019-03-27 |
| **Updated** | 2019-03-27 |

## Body

For some symbolic computing (especially for finding high level derivatives) with sympy, it will be time-consuming with single thread. If there is a possibility, for the symbolic computing which can build into small parts (like differentiate with addition expression), it will be awesome when enabling multi-process. 
