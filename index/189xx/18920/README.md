# 18920: Incorrect plot of exponential expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18920](https://github.com/sympy/sympy/issues/18920) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2020-03-21 |
| **Updated** | 2020-03-25 |

## Body

While trying to add a plotting feature for the `stats` module, I found the following issue with plotting.
```
>>> from sympy.stats import *
>>> from sympy.abc import x
>>> X = Exponential('X', 300)
>>> density(X)(x)
300*exp(-300*x)
```
While plotting the density(X)(x), I got the following plot(in the below attached screenshot)
![IMG_20200321_160059](https://user-images.githubusercontent.com/55887635/77224667-ebde5a00-6b8d-11ea-94cb-7ac27b29e5f6.jpg)


