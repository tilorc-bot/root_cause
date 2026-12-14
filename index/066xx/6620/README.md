# 6620: Identify and fix duplicate citations in the pdf docs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6620](https://github.com/sympy/sympy/issues/6620) |
| **State** | open |
| **Labels** | `Bug`, `Documentation`, `imported` |
| **Opened** | 2012-11-23 |
| **Updated** | 2021-11-19 |

## Body

```
The pdf docs show many duplicate references: We have multiple times the same citation but with a different "label" in front, and I think we also have some refs with the same "label" but they are actually different citations. This should be cleaned up.

If you check out the sympy repository, you build the pdf docs (provided the dependencies are installed on your system) by:

cd doc
make latex
cd _build/latex
make
```

Original issue for #6620: http://code.google.com/p/sympy/issues/detail?id=3521
Original author: https://code.google.com/u/102137482174297837682/

