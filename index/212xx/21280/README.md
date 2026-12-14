# 21280: Matplotlib will not render LaTex without it installed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21280](https://github.com/sympy/sympy/issues/21280) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2021-04-09 |
| **Updated** | 2021-12-31 |

## Body

https://github.com/sympy/sympy/blob/master/doc/src/tutorial/printing.rst

"If mathrm{LaTeX} is not installed, but Matplotlib is installed, it will use the Matplotlib rendering engine"

Best I can tell this is not true. At least it could be clearer. Matplotlib will not render LaTex without LaTex being installed on the host. Matplotlib has to run the LaTex processes to generate the image.

Bobby
