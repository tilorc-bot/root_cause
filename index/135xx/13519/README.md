# 13519: Change single backticks in Sphinx to render as code

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13519](https://github.com/sympy/sympy/issues/13519) |
| **State** | open |
| **Labels** | `Code quality`, `Documentation`, `GSoD` |
| **Opened** | 2017-10-23 |
| **Updated** | 2023-02-25 |

## Body

Right now single backticks, like \`this\` in a docstring render as math. You need double backticks like \`\`this\`\` to render as code. 

This confuses just about everyone because it's different from markdown, which is what GitHub uses for comments and so on. 

[Apparently](https://stackoverflow.com/questions/22256995/restructuredtext-in-sphinx-and-docstrings-single-vs-double-back-quotes-or-back) you can set the single backticks to anything. I think the mathjax extension just sets it to math by default. 

We do have a decent amount of math in our docstrings, but you can also use :math:\`math\`. I wonder if it would also be possible to make it use dollar signs. I suspect for every docstring currently using single backquotes for math there are two using it incorrectly for code. 
