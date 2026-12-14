# 13605: 1 > Max(0, 1 - a) should evaluate when a is positive

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13605](https://github.com/sympy/sympy/issues/13605) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2017-11-14 |
| **Updated** | 2020-02-26 |

## Body

```python
>> a = var('a', positive=True)
>> 1 > Max(0, 1 - a)
True  <--- this should be the result instead of the current unevaluated Relational
```

In the process of fixing that, `1 >= Max(0, Dummy(nonnegative=True))` will also probably work (as well as relationships with `<`, `<=` and Min instead of Max.
