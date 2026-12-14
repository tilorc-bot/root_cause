# 18882: Backtracking and revealing default assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18882](https://github.com/sympy/sympy/issues/18882) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2020-03-16 |
| **Updated** | 2020-03-22 |

## Body

I see there are some problems of the new assumption system that it is not able to resolve some facts inferred from the default assumption associated with the symbol.
I think that the the old assumptions system could solve because it has some backtracking.

For example, if the new assumptions system backtracks the conditions of `Q.invertible` and reveals some assumptions then the problem like below should be solved.

```python3
>>> from sympy import *
>>> from sympy.matrices.expressions.fourier import DFT, IDFT

>>> ask(Q.unitary(DFT(n)))
True
>>> ask(Q.invertible(DFT(n)))

>>> ask(Q.invertible(DFT(n)), Q.unitary(DFT(n)))
True
```
