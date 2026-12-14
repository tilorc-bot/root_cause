# 19023: setting ylim doesn't set ticklabels

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19023](https://github.com/sympy/sympy/issues/19023) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2020-03-30 |
| **Updated** | 2020-04-01 |

## Body

Any plot with `ylim` greater than their actual limits have this issue. I think this issue should be addressed separately
![Screenshot from 2020-03-30 16-37-09](https://user-images.githubusercontent.com/36269672/77906141-14a8d280-72a5-11ea-9bdb-a7e2afe2c494.png)
.

_Originally posted by @prshnt19 in https://github.com/sympy/sympy/pull/18974#issuecomment-605936959_

![Screenshot from 2020-03-30 17-50-27](https://user-images.githubusercontent.com/36269672/77911758-fd6ee280-72ae-11ea-8056-7104d82b3977.png)

The tick labels on the yaxis should be set automatically as ylimits are changed.
