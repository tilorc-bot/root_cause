# 14048: Documentation example of Plotting Geometric Entities does not work

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14048](https://github.com/sympy/sympy/issues/14048) |
| **State** | open |
| **Labels** | `geometry`, `plotting` |
| **Opened** | 2018-01-30 |
| **Updated** | 2021-01-04 |

## Body

[Plotting Geometric Entities](http://docs.sympy.org/latest/modules/plotting.html#plotting-geometric-entities) example has several issues:

1. Why is it in IPython notebook format, unlike all other examples which show terminal prompt `>>>`?
2. `c.tangent_line(c.random_point())` throws an error: there is no `'tangent_line` method. Probably should be `c.tangent_lines(c.random_point())[0]`.
3. How to show the resulting plot? `p.show()` throws an error, something about `ValueError: min() arg is an empty sequence`.

Based on [Stack Overflow post](https://stackoverflow.com/q/48529746)
