# 18299: Quantile function gives NaN, broken for discrete random variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18299](https://github.com/sympy/sympy/issues/18299) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2020-01-11 |
| **Updated** | 2022-01-26 |

## Body

```
>>> from sympy.stats import Poisson, quantile
>>> quantile(Poisson("P",1))(0.9)
nan
>>> quantile(Poisson("P",1))(0.6)
nan

```
Also ,
```
>>>quantile(Poisson("P",1)(0.5)
_x
```
gives the inaccurate result.
