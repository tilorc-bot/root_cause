# 14215: approximants.py, in the series folder, is it correct

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14215](https://github.com/sympy/sympy/issues/14215) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2018-02-15 |
| **Updated** | 2022-01-26 |

## Body

The docs say that it performs Pade approximation
Pade approximants of a function f are a sequence of rational functions which converge to f
In an example in the docs, a list of Fibonacci numbers is given, and then approximants is applied to the list to create a list of rational functions
Which function is being approximated
This seems very strange to me
When I have seen Pade approximants being used, it would be of the form `Pade(exp(x), 0)`, where it would produce f_1, f_2, f_3, ... , a sequence of rational functions that approximate exp in a neighbourhood of `0`





