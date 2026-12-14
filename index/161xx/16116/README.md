# 16116: Displaying geometries in IPython had changed from svg to latex

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16116](https://github.com/sympy/sympy/issues/16116) |
| **State** | open |
| **Labels** | `IPython`, `geometry`, `printing`, `printing.latex` |
| **Opened** | 2019-03-01 |
| **Updated** | 2019-03-01 |

## Body

<img src="https://user-images.githubusercontent.com/34944973/53634822-996a8c80-3c5e-11e9-888e-885a652d48b1.png" width="384px">

#15368 had added `_repr_latex_` to all module, and I it is having more precedence than `_repr_svg_` which geometries have.

