# 17833: LaTeX rendering hides truth about substitution, leads to confusion

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17833](https://github.com/sympy/sympy/issues/17833) |
| **State** | open |
| **Labels** | `printing.latex` |
| **Opened** | 2019-11-01 |
| **Updated** | 2020-10-20 |

## Body

I gave my students a problem which required substituting for functions of a single variable in an expression. Quite a few of them got caught working in the notebook because the LaTeX rendering effectively hid the incorrect substitution they did.

Here is an example:
![Selection_607](https://user-images.githubusercontent.com/276007/68025822-0cebf000-fc6b-11e9-8a91-737158db31c8.png)

Notice how it loks like you could solve for dg/dt when looking at the latex rendering, but if you look a the repr you see that one of the dg/dt's are inside a derivative.

What is the best practice for not getting caught by this? We do lots of subs() of functions.

Or should this be improved to display more informatively to the user.

