# 8031: init_printing() forecolor change in IPython Notebook only works with PNG

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8031](https://github.com/sympy/sympy/issues/8031) |
| **State** | open |
| **Labels** | `IPython` |
| **Opened** | 2014-09-13 |
| **Updated** | 2019-03-24 |

## Body

I'm having a similar problem to Issue https://github.com/sympy/sympy/issues/7786, where setting the forecolor of rendered LaTeX does not result in a color change. LaTeX printing _is_ rendered, but remains black when printing with LaTeX or mathjax. However, choosing PNG _does_ render the correct color, but I'd prefer not to use it (low image quality for presenting).

The difference to Issue https://github.com/sympy/sympy/issues/7786 is that I actually have LaTeX installed on my PATH (can raise it from the cmd prompt) and am in a different environment (Win7 64bit). Here's a test case to illustrate:

![screenshot003](https://cloud.githubusercontent.com/assets/6632954/4259731/250cb34a-3b0f-11e4-9d66-c00806549273.png)

