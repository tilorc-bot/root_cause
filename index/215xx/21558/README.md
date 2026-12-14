# 21558: extra digits printed when Float rounds to integer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21558](https://github.com/sympy/sympy/issues/21558) |
| **State** | open |
| **Labels** | `core`, `core.numbers`, `floats` |
| **Opened** | 2021-06-01 |
| **Updated** | 2021-06-13 |

## Body

```python
>>> S(1.1).round(1)
1.1
>>> srepr(_)
"Float('1.0996', precision=10)"
>>> S(1.0).round(1)
1.00000000000000
>>> srepr(_)
"Float('1.0', precision=53)"  <--
>>> Float('1.0', precision=10)  <--- prec should be 10 instead of 53
1.0
```
