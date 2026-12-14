# 27449: ask(Q.imaginary(I * oo)) wrongly returns True

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27449](https://github.com/sympy/sympy/issues/27449) |
| **State** | open |
| **Labels** | `Wrong Result`, `assumptions` |
| **Opened** | 2025-01-05 |
| **Updated** | 2025-01-27 |

## Body

```python
>>>from sympy import oo, I, ask, Q
>>>z = I * oo
>>>ask(Q.imaginary(z))
True
```
I believe an imaginary number times infinity is usually undefined.
