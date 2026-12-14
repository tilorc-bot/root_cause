# 14476: QQ.algebraic_field(Rational) should be just QQ

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14476](https://github.com/sympy/sympy/issues/14476) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-03-11 |
| **Updated** | 2019-02-26 |

## Body

or raise some exception.

Following doesn't have any sense:
```python
In [2]: QQ.algebraic_field(Rational(1, 7))
Out[2]: QQ<1/7>
```

