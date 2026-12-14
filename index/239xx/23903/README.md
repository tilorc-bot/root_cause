# 23903: importing from abc in polyroots.py removes O from clashing symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23903](https://github.com/sympy/sympy/issues/23903) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2022-08-09 |
| **Updated** | 2024-01-20 |

## Body

Why is it that when I try to import `z` from abc in polyroots.py, it caused a doctest of sympify to fail?
```python
>>> doctest('sympify')  # fails at sympy\sympy\core\sympify.py", line 193
Failed example:
    set(_clash1)
Expected:
    {'E', 'I', 'N', 'O', 'Q', 'S'}
Got:
    {'E', 'I', 'N', 'Q', 'S'}
```
Is this something that can be fixed?
