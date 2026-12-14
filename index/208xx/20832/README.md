# 20832: physics.units - dimensional analysis/nondimensionalization addition

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20832](https://github.com/sympy/sympy/issues/20832) |
| **State** | open |
| **Labels** | `physics`, `physics.units` |
| **Opened** | 2021-01-20 |
| **Updated** | 2022-09-12 |

## Body

Hey!

I have developed a prototype Python package that deals with physical dimensional analysis:

https://github.com/cheind/sympy-nondim

In particular, sympy-nondim calculates from an unknown relation of (dimensional) variables, a new relation of (usually fewer) dimensionless variables.

While dimensional analysis seems to be part of sympy.physics, it seems such a particular application of it is missing. Hence I wanted to know whether there is potential interest in having this as an addition to sympy.physics?
