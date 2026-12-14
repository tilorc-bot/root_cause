# 17486: non-canonical Piecewise results

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17486](https://github.com/sympy/sympy/issues/17486) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise` |
| **Opened** | 2019-08-22 |
| **Updated** | 2019-12-17 |

## Body

I get one of two alternating forms when entering, repeatedly, the following expression in the same session:
```python
>>> Piecewise((nan, ITE(ceiling(oo/c) <= 0, True, ITE(c > 0, Eq(c, 0), False))))

Piecewise((nan, ITE(ceiling(oo/c) <= 0, True, ITE(c > 0, Eq(c, 0), False))))
>>> Piecewise((nan, ITE(ceiling(oo/c) <= 0, True, ITE(c > 0, Eq(c, 0), False))))

Piecewise((nan, c < 0))
```
Not sure where the indeterminism is located.
