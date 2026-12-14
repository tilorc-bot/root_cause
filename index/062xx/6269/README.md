# 6269: doctests don't save redirected output of txt runs until end of the run

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6269](https://github.com/sympy/sympy/issues/6269) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `imported` |
| **Opened** | 2012-03-20 |
| **Updated** | 2021-11-19 |

## Body

When I redirect doctest output to a file, only the *py output is written to the file during testing. The *txt results don't appear until the run is over. (While sending the output to stdout, however, they appear as they are completed.) So "tail doc_output" never shows the txt results until the whole run is over.

Original issue for #6269: http://code.google.com/p/sympy/issues/detail?id=3170
Original author: https://code.google.com/u/117933771799683895267/

