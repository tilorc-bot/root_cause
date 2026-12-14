# 18632: Try something other than inkscape for the pdf docs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18632](https://github.com/sympy/sympy/issues/18632) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2020-02-11 |
| **Updated** | 2020-02-14 |

## Body

The pdf docs build (`make latex`) currently uses inkscape to convert some svg files to pdf. 

Inkscape is a rather heavy dependency for doing this. In particular, it's quite difficult to get installed on Mac. I imagine it is even harder on Windows. 

We should see if we can use something lighter weight and get the same results. https://superuser.com/questions/381125/how-do-i-convert-an-svg-to-a-pdf-on-linux suggests that rsvg-convert should work (rsvg-convert is already better than inkscape because on Mac it can be installed with conda-forge). There may be something better as well. We could also look for things that convert to another format usable by LaTeX.
