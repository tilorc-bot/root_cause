# 22430: resolution of relational operators

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22430](https://github.com/sympy/sympy/issues/22430) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-11-06 |
| **Updated** | 2021-11-07 |

## Body

I'm not sure how routines should be written so both of these give the same answer:
```python
>>> var('x',real=1)
x
>>> floor(x)<=x
True
>>> x>=floor(x)
x >= floor(x)
```
I don't think each routine should try reverse args otherwise there would be a recursion error. What is the right way to handle this so regardless of how the relational is expressed it evaluates?
