# 25563: Using the $...$ notation in our docstrings causes math to be unrenderable by tools other than Sphinx

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25563](https://github.com/sympy/sympy/issues/25563) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2023-08-21 |
| **Updated** | 2023-08-21 |

## Body

Take the IDE Spyder for example. Spyder will attempt to render the doc strings in a nice format in the IDE. Here is the `gamma()` function:
![image](https://github.com/sympy/sympy/assets/276007/854f592b-df4a-42e7-9a2f-79968442a780)

If we use the restructuredtext `:math:` or `.. math::` Spyder renders the mathmatics nicely. But if we use the dollar sign notation, which is not a supported restructuredtext format then the math does not render, e.g.:

![image](https://github.com/sympy/sympy/assets/276007/8ab662b2-777b-4ae4-8210-d34413d4fae7)

(that is from a recent PR https://github.com/sympy/sympy/pull/25553)

The conclusion is that if we use specialized notation based on Sphinx plugins, other tools, like an IDE, aren't going to be able to render our documentation unless some kind of dollar sign plugin is made for that tool (or for a RestructredText parser). Jupyter Lab can render documenation too (I think), so I guess it would have the same issue.


