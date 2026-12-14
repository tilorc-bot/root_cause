# 23544: How to convert a sequence to a vector?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23544](https://github.com/sympy/sympy/issues/23544) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-05-26 |
| **Updated** | 2022-05-27 |

## Body

With `SeqFormula`, I define a sequence $(1, t, t^2, \cdots, t^N)$ :

```python
N = symbols('N', integer=True, positive=True)
t = symbols('t')
T = SeqFormula(t**i, (i, 0, N))
```
How can I convert it to vector $[1, t, t^2, \cdots, t^N]^T$ for subsequent symbolic computation?

Or is there any other method to get the vector? Note that N is a symbol, not a specific number.

