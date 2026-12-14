# 17718: [Feature Request]: Add function `approx(expr, sym_quant_dict: dict)` for ignoring less important term for physics formula use.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17718](https://github.com/sympy/sympy/issues/17718) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2019-10-09 |
| **Updated** | 2019-10-15 |

## Body

It would be awesome to add mechanism to abound insignificant term in expression according to `sym_quant_dict`, this is some thing similar to the argument in `expr.subs`. The only difference is `approx` function (request to new add) use this argument key's value as quantity level reference.

For example:

```python3
>>> approx(a*b+c, {a: 100000, b: 10000, c:0.01})
a*b

>>> approx((x**5+a)/(y**3+b), {x: 1000000, y: 100000, a: 0.0001, b:0.00001})
x**5/y**3


>>> approx(sin(theta), {theta: 0.0000000000000001})
theta

>>> approx(tan(theta), {theta: 0.0000000000000001})
theta

```

The return value or essential argument can be determine after further discussion.

This type of function is helpful and awesome.
