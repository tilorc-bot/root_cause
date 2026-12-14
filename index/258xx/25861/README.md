# 25861: `KroneckerDelta(x, m, (0, k)).diff(j)` needs better `_eval_derivative`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25861](https://github.com/sympy/sympy/issues/25861) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2023-11-02 |
| **Updated** | 2023-11-14 |

## Body

When a delta range is given then the delta range should not be differentiated. I'm not sure what is supposed to happen, but the `_eval_derivative` routine needs to be defined or modified for KD.
```
>>> KroneckerDelta(x, m, (0, k - 1)).diff(x)
Traceback (most recent call last):
...
AttributeError: 'Tuple' object has no attribute 'diff'
```
