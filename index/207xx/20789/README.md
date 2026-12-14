# 20789: Wrong fact in ask_generated.py

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20789](https://github.com/sympy/sympy/issues/20789) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2021-01-13 |
| **Updated** | 2021-01-13 |

## Body

This issue is reported in #20783.

`ask_generated.py` contains wrong fact.

https://github.com/sympy/sympy/blob/825a011f3c09101ce5d0c9f75c66387384810433/sympy/assumptions/ask_generated.py#L189

Here, `Q.infinite` implies `Q.extended_real`. This results following behavior in `master`:
```python
In [1]: ask(Q.extended_real(x), Q.infinite(x))
Out[1]: True
```

This is wrong since `zoo` is infinite but not extended real. It seems that we have to fix `get_known_facts()` in `ask.py`.
