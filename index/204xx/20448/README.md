# 20448: Allowing different types of matrices in MarkovChains

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20448](https://github.com/sympy/sympy/issues/20448) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2020-11-18 |
| **Updated** | 2021-03-20 |

## Body

This idea was earlier was suggested by @Maelstrom6 but due to preserve simplicity of API and it's implementation I wanted to avoid that. However, we can satisfy both the requirements of simplicity and flexibility by adding a conversion layer for different types of matrices. Basically the following should happen,

1. Any Concrete Matrix -> Conversion Layer -> `sympy.Matrix` -> Existing query handler for MarkovChains.
2. Any Symbolic Matrix -> Conversion Layer -> `sympy.MatrixSymbol` -> Existing query handler for MarkovChains

This way the algorithm will be kept untouched and the API will become more flexible. I don't know if anybody has suggested this earlier or not, opening this issue so that we don't forget to work on this.
