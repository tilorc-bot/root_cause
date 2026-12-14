# 21382: Bug with single-element Pandas Series

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21382](https://github.com/sympy/sympy/issues/21382) |
| **State** | open |
| **Labels** | `external` |
| **Opened** | 2021-04-25 |
| **Updated** | 2021-04-26 |

## Body

When performing an operation like `scalar sympy` `arithmetic operator` `single element pandas series` Sympy behaves unexpectedly.

Example: 

```
In [1]: import sympy

In [2]: import pandas

In [3]: scalar_rational = sympy.Rational(4, 3)

In [4]: single_element_rational_series = pandas.Series([sympy.Rational(5,4)])

In [5]: multi_element_rational_series = pandas.Series([sympy.Rational(5,3), sympy.Rational(6,5)])

In [6]: single_element_rational_series * scalar_rational
Out[6]: 
0    5/3
dtype: object

In [7]: multi_element_rational_series * scalar_rational
Out[7]: 
0    20/9
1     8/5
dtype: object

In [8]: scalar_rational * multi_element_rational_series
Out[8]: 
0    20/9
1     8/5
dtype: object

In [9]: scalar_rational * single_element_rational_series
Out[9]: 1.66666666666667
```

Note that the `scalar * single_element_series` case not only yields a scalar instead of a `Series`, but it also evaluates the `sympy` `Rational` as a floating point.

Note that the reverse case of `single_element_series * scalar` works as expected.
