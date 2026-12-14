# 14294: to_number_field should be idempotent for single extension

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14294](https://github.com/sympy/sympy/issues/14294) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-02-20 |
| **Updated** | 2019-02-26 |

## Body

```
In [1]: to_number_field(I)
Out[1]: ⅈ

In [2]: to_number_field(_1)
Out[2]: ⅈ

In [3]: srepr(_1)
Out[3]: 'AlgebraicNumber(I, [Integer(1), Integer(0)])'

In [4]: srepr(_2)
Out[4]: 'AlgebraicNumber(AlgebraicNumber(I, [Integer(1), Integer(0)]), [Integer(1), Integer(0)])'
```
