# 19263: [Feature Request] Scatter plots support

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19263](https://github.com/sympy/sympy/issues/19263) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2020-05-07 |
| **Updated** | 2023-08-21 |

## Body

While working on #19073 for adding wrapper of plotting in `stats` module to plot `density` and `cdf` of the random variables, I found that the `plot` function works good with the continuous random variable but to plot FRV and DRV, it will be good to have scatter plots available in `plotting`, so as to allow discrete plots as [here](https://upload.wikimedia.org/wikipedia/commons/thumb/1/16/Poisson_pmf.svg/325px-Poisson_pmf.svg.png)
